from typing import Dict, List
import pandas as pd
import numpy as np
import json
import google.generativeai as genai

from langchain.tools import Tool
from langchain.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from ..react_base import ReactSegmentationStrategy
from .schemas import TagAnalysisResult, GreenSpaceTag, ClusterTagAssignment

class GreenSpacesReactSegmenter(ReactSegmentationStrategy):
    """ReAct agent for green spaces segmentation with reasoning capabilities"""
    
    def __init__(self):
        tools = self._create_tools()
        # Initialize through parent class which handles Gemini LLM setup
        super().__init__(tools)
        
        # Setup Pydantic output parser for structured JSON output
        self.tag_parser = PydanticOutputParser(pydantic_object=TagAnalysisResult)
        self.cluster_parser = PydanticOutputParser(pydantic_object=ClusterTagAssignment)
    
    def _create_tools(self):
        """Create custom tools for green space analysis with enhanced dynamic analysis"""
        return [
            Tool(
                name="calculate_statistics",
                func=self._calculate_statistics_wrapper,
                description="Calculate descriptive statistics (mean, median, std, min, max, quartiles) for numerical data. Input should be a string with the column name like 'maintenance_score'."
            ),
            Tool(
                name="analyze_green_density",
                func=self._analyze_green_density_wrapper,
                description="Analyze green space per capita and categorize density levels using dynamic quartile-based thresholds. Input should be a string with the column name like 'green_space_per_capita'."
            ),
            Tool(
                name="evaluate_maintenance_quality",
                func=self._evaluate_maintenance_quality_wrapper,
                description="Evaluate maintenance scores and categorize quality levels using dynamic data-driven thresholds. Input should be a string with the column name like 'maintenance_score'."
            ),
            Tool(
                name="assess_park_size_distribution",
                func=self._assess_park_size_distribution_wrapper,
                description="Analyze park size distribution and identify patterns using dynamic statistical analysis. Input should be a string with two column names separated by comma like 'avg_park_size,num_green_spaces'."
            ),
            Tool(
                name="calculate_accessibility_score",
                func=self._calculate_accessibility_score_wrapper,
                description="Calculate accessibility score with dynamic weighting based on data variability. Input should be a string with two column names separated by comma like 'green_space_per_capita,num_green_spaces'."
            ),
            Tool(
                name="identify_clusters",
                func=self._identify_clusters_wrapper,
                description="Identify natural clusters using enhanced statistical patterns with dynamic boundaries and correlation analysis. Input should be 'all' to analyze all numeric columns."
            ),
            Tool(
                name="compare_neighborhoods",
                func=self._compare_neighborhoods_wrapper,
                description="Compare neighborhoods across multiple metrics with dynamic outlier detection and statistical analysis. Input should be a string with the column name like 'maintenance_score'."
            ),
            Tool(
                name="generate_dynamic_tags",
                func=self._generate_dynamic_tags_wrapper,
                description="Generate dynamic tags based on statistical patterns and data characteristics. Input should be 'all' to analyze all numeric columns."
            ),
            Tool(
                name="analyze_spatial_correlations",
                func=self._analyze_spatial_correlations_wrapper,
                description="Analyze correlations between green space and other urban features for cross-feature insights. Input should be 'all' to analyze all correlations."
            )
        ]
    
    def _create_analysis_prompt(self, features: pd.DataFrame) -> str:
        """Create analysis prompt for green spaces segmentation with JSON output format"""
        predefined_tags = GreenSpaceTag.get_all_tags()
        tag_rules = "\n".join([f"- {tag.tag}: {tag.rule} ({tag.description})" for tag in predefined_tags])
        
        format_instructions = self.tag_parser.get_format_instructions()
        
        return f"""
Analyze green space data for {len(features)} neighborhoods. You have access to tools that can:

1. Calculate descriptive statistics (mean, median, standard deviation, min, max, quartiles)
2. Analyze green space density patterns using dynamic quartile-based thresholds
3. Evaluate maintenance quality levels using data-driven thresholds
4. Assess park size distribution with dynamic pattern analysis
5. Calculate accessibility scores with dynamic weighting
6. Identify natural clusters using enhanced statistical patterns
7. Compare neighborhoods with dynamic outlier detection
8. Generate dynamic tags based on statistical patterns
9. Analyze spatial correlations between green space and other urban features

Available data columns: {list(features.columns)}

PREDEFINED TAG RULES (use these exact tags when conditions are met):
{tag_rules}

Task: Use the available tools to analyze this neighborhood data and assign appropriate tags based on the predefined rules.

Think step by step and use the tools to:
1. Calculate statistical distributions and dynamic thresholds for each metric
2. Apply the predefined tag rules to each neighborhood using data-driven comparisons
3. Generate additional dynamic tags based on statistical patterns
4. Create JSON output with tags and reasoning

{format_instructions}

Return structured JSON output following the format instructions above.
"""
    
    def _parse_agent_output(self, output: str, features: pd.DataFrame) -> Dict[str, List[str]]:
        """Parse agent output using Pydantic to extract structured tag assignments"""
        try:
            # Try to parse as structured JSON output
            parsed_result = self.tag_parser.parse(output)
            
            if isinstance(parsed_result, TagAnalysisResult):
                # Single neighborhood result
                return {parsed_result.neighborhood: parsed_result.tags}
            else:
                # Handle multiple neighborhoods or fallback
                return self._parse_fallback_output(output, features)
                
        except Exception as e:
            print(f"JSON parsing failed, using fallback: {e}")
            return self._parse_fallback_output(output, features)
    
    def _parse_fallback_output(self, output: str, features: pd.DataFrame) -> Dict[str, List[str]]:
        """Fallback parsing for when JSON output fails"""
        try:
            # Try to extract JSON from the output
            json_start = output.find('{')
            json_end = output.rfind('}') + 1
            if json_start != -1 and json_end != -1:
                json_str = output[json_start:json_end]
                data = json.loads(json_str)
                
                if 'neighborhood' in data and 'tags' in data:
                    return {data['neighborhood']: data['tags']}
                elif 'tags' in data:
                    # Assign same tags to all neighborhoods
                    tags = data['tags']
                    return {row['neighborhood']: tags for _, row in features.iterrows()}
                    
        except json.JSONDecodeError:
            pass
            
        # Final fallback: extract tags from text
        tags = []
        lines = output.split('\n')
        for line in lines:
            if '#' in line:
                potential_tags = [tag.strip() for tag in line.split() if tag.startswith('#')]
                tags.extend(potential_tags)
        
        normalized_tags = [self._normalize_tag(tag) for tag in tags if tag.strip()]
        return {row['neighborhood']: normalized_tags for _, row in features.iterrows()}
    
    # Wrapper methods for LangChain tool compatibility
    def _calculate_statistics_wrapper(self, column_name: str) -> dict:
        """Wrapper for calculate_statistics that accepts string input"""
        if hasattr(self, 'features_df') and column_name in self.features_df.columns:
            return super()._calculate_statistics(self.features_df[column_name])
        return {"error": f"Column '{column_name}' not found in features data"}
    
    def _analyze_green_density_wrapper(self, column_name: str) -> dict:
        """Wrapper for analyze_green_density that accepts string input"""
        if hasattr(self, 'features_df') and column_name in self.features_df.columns:
            return self._analyze_green_density(self.features_df[column_name])
        return {"error": f"Column '{column_name}' not found in features data"}
    
    def _evaluate_maintenance_quality_wrapper(self, column_name: str) -> dict:
        """Wrapper for evaluate_maintenance_quality that accepts string input"""
        if hasattr(self, 'features_df') and column_name in self.features_df.columns:
            return self._evaluate_maintenance_quality(self.features_df[column_name])
        return {"error": f"Column '{column_name}' not found in features data"}
    
    def _assess_park_size_distribution_wrapper(self, columns_input: str) -> dict:
        """Wrapper for assess_park_size_distribution that accepts string input"""
        if hasattr(self, 'features_df'):
            columns = [col.strip() for col in columns_input.split(',')]
            if len(columns) == 2 and all(col in self.features_df.columns for col in columns):
                return self._assess_park_size_distribution(
                    self.features_df[columns[0]],
                    self.features_df[columns[1]]
                )
        return {"error": "Invalid columns input. Expected format: 'column1,column2'"}
    
    def _calculate_accessibility_score_wrapper(self, columns_input: str) -> dict:
        """Wrapper for calculate_accessibility_score that accepts string input"""
        if hasattr(self, 'features_df'):
            columns = [col.strip() for col in columns_input.split(',')]
            if len(columns) == 2 and all(col in self.features_df.columns for col in columns):
                return self._calculate_accessibility_score(
                    self.features_df[columns[0]],
                    self.features_df[columns[1]]
                )
        return {"error": "Invalid columns input. Expected format: 'column1,column2'"}
    
    def _identify_clusters_wrapper(self, input_str: str) -> dict:
        """Wrapper for identify_clusters that accepts string input"""
        if hasattr(self, 'features_df') and input_str.lower() == 'all':
            return self._identify_clusters(self.features_df)
        return {"error": "Input should be 'all' to analyze all numeric columns"}
    
    def _compare_neighborhoods_wrapper(self, column_name: str) -> dict:
        """Wrapper for compare_neighborhoods that accepts string input"""
        if hasattr(self, 'features_df') and column_name in self.features_df.columns:
            return self._compare_neighborhoods(self.features_df)
        return {"error": f"Column '{column_name}' not found in features data"}
    
    def _generate_dynamic_tags_wrapper(self, input_str: str) -> dict:
        """Wrapper for generate_dynamic_tags that accepts string input"""
        if hasattr(self, 'features_df') and input_str.lower() == 'all':
            return self._generate_dynamic_tags(self.features_df)
        return {"error": "Input should be 'all' to analyze all numeric columns"}
    
    def _analyze_spatial_correlations_wrapper(self, input_str: str) -> dict:
        """Wrapper for analyze_spatial_correlations that accepts string input"""
        if hasattr(self, 'features_df') and input_str.lower() == 'all':
            return self._analyze_spatial_correlations(self.features_df)
        return {"error": "Input should be 'all' to analyze all correlations"}
    
    # Original tool implementations
    def _calculate_statistics(self, data: pd.Series) -> dict:
        """Calculate descriptive statistics for numerical data - uses base class method"""
        return super()._calculate_statistics(data)
    
    def _analyze_green_density(self, per_capita_data: pd.Series) -> dict:
        """Analyze green space density patterns with dynamic thresholds"""
        stats = self._calculate_statistics(per_capita_data)
        distribution = self._analyze_distribution(per_capita_data)
        
        # Dynamic threshold calculation based on data distribution
        q1, q3 = stats["q1"], stats["q3"]
        iqr = stats["iqr"]
        
        # Calculate density levels based on quartiles
        if stats["median"] > q3 + iqr * 0.5:
            density_level = "very_high"
        elif stats["median"] > q3:
            density_level = "high"
        elif stats["median"] > q1:
            density_level = "medium"
        else:
            density_level = "low"
            
        return {
            "density_level": density_level,
            "statistics": stats,
            "distribution_analysis": distribution,
            "interpretation": f"Overall {density_level.replace('_', ' ')} green space density based on dynamic quartile analysis",
            "dynamic_thresholds": {
                "very_high_threshold": float(q3 + iqr * 0.5),
                "high_threshold": float(q3),
                "medium_threshold": float(q1),
                "low_threshold": float(q1 - iqr * 0.5)
            }
        }
    
    def _evaluate_maintenance_quality(self, scores: pd.Series) -> dict:
        """Evaluate maintenance quality with dynamic thresholds"""
        stats = self._calculate_statistics(scores)
        distribution = self._analyze_distribution(scores)
        
        # Dynamic quality thresholds based on data distribution
        q1, q3 = stats["q1"], stats["q3"]
        
        if stats["median"] > q3 + (q3 - q1) * 0.5:
            quality = "excellent"
        elif stats["median"] > q3:
            quality = "good"
        elif stats["median"] > q1:
            quality = "fair"
        else:
            quality = "poor"
            
        return {
            "quality_level": quality,
            "statistics": stats,
            "distribution_analysis": distribution,
            "interpretation": f"Overall {quality} maintenance quality based on dynamic quartile analysis",
            "dynamic_thresholds": {
                "excellent_threshold": float(q3 + (q3 - q1) * 0.5),
                "good_threshold": float(q3),
                "fair_threshold": float(q1),
                "poor_threshold": float(q1 - (q3 - q1) * 0.5)
            }
        }
    
    def _assess_park_size_distribution(self, sizes: pd.Series, counts: pd.Series) -> dict:
        """Assess park size distribution with dynamic patterns"""
        size_stats = self._calculate_statistics(sizes)
        count_stats = self._calculate_statistics(counts)
        size_distribution = self._analyze_distribution(sizes)
        count_distribution = self._analyze_distribution(counts)
        
        # Dynamic pattern analysis based on data characteristics
        size_q1, size_q3 = size_stats["q1"], size_stats["q3"]
        count_q1, count_q3 = count_stats["q1"], count_stats["q3"]
        
        if size_stats["median"] > size_q3 and count_stats["median"] > count_q3:
            pattern = "large_parks_good_distribution"
        elif size_stats["median"] > size_q1:
            pattern = "medium_parks"
        else:
            pattern = "small_parks_limited"
            
        return {
            "distribution_pattern": pattern,
            "size_statistics": size_stats,
            "count_statistics": count_stats,
            "size_distribution": size_distribution,
            "count_distribution": count_distribution,
            "interpretation": f"Park distribution pattern: {pattern.replace('_', ' ')} based on dynamic quartile analysis"
        }
    
    def _calculate_accessibility_score(self, per_capita: pd.Series, counts: pd.Series) -> dict:
        """Calculate accessibility scores with dynamic weighting"""
        # Dynamic weighting based on data variability
        per_capita_std = per_capita.std()
        counts_std = counts.std()
        total_std = per_capita_std + counts_std
        
        if total_std > 0:
            per_capita_weight = per_capita_std / total_std
            counts_weight = counts_std / total_std
        else:
            per_capita_weight = 0.6
            counts_weight = 0.4
            
        accessibility_scores = (per_capita * per_capita_weight) + (np.log1p(counts) * counts_weight)
        stats = self._calculate_statistics(accessibility_scores)
        distribution = self._analyze_distribution(accessibility_scores)
        
        return {
            "scores": accessibility_scores.tolist(),
            "statistics": stats,
            "distribution_analysis": distribution,
            "interpretation": f"Accessibility scores range from {stats['min']:.2f} to {stats['max']:.2f} with dynamic weighting",
            "dynamic_weights": {
                "per_capita_weight": float(per_capita_weight),
                "counts_weight": float(counts_weight)
            }
        }
    
    def _identify_clusters(self, features_df: pd.DataFrame) -> dict:
        """Identify natural clusters using statistical patterns with enhanced analysis"""
        numeric_cols = ['green_space_per_capita', 'maintenance_score', 'avg_park_size', 'num_green_spaces']
        features = features_df[numeric_cols]
        
        # Enhanced cluster analysis with dynamic boundaries
        clusters = {}
        patterns = {}
        
        for col in numeric_cols:
            col_data = features[col].dropna()
            if len(col_data) > 0:
                stats = self._calculate_statistics(col_data)
                distribution = self._analyze_distribution(col_data)
                pattern_analysis = self._identify_patterns(col_data)
                
                q1, q3 = stats["q1"], stats["q3"]
                iqr = stats["iqr"]
                
                clusters[col] = {
                    "low": float(q1 - iqr * 0.25),
                    "medium_low": float(q1),
                    "medium_high": float(q3),
                    "high": float(q3 + iqr * 0.25),
                    "distribution": stats,
                    "pattern_analysis": pattern_analysis
                }
                
                patterns[col] = pattern_analysis
        
        # Cross-feature correlation analysis
        correlations = {}
        for i, col1 in enumerate(numeric_cols):
            for col2 in numeric_cols[i+1:]:
                try:
                    corr = features[col1].corr(features[col2])
                    correlations[f"{col1}_{col2}"] = {
                        "correlation": float(corr),
                        "strength": "strong" if abs(corr) > 0.7 else "moderate" if abs(corr) > 0.3 else "weak",
                        "direction": "positive" if corr > 0 else "negative"
                    }
                except:
                    pass
        
        return {
            "feature_clusters": clusters,
            "cross_feature_patterns": patterns,
            "correlations": correlations,
            "interpretation": "Enhanced cluster analysis with dynamic boundaries and pattern detection"
        }
    
    # Additional dynamic analysis tools
    def _generate_dynamic_tags(self, features_df: pd.DataFrame) -> dict:
        """Generate dynamic tags based on statistical patterns"""
        dynamic_tags = {}
        numeric_cols = ['green_space_per_capita', 'maintenance_score', 'avg_park_size', 'num_green_spaces']
        
        for col in numeric_cols:
            col_data = features_df[col].dropna()
            if len(col_data) > 0:
                stats = self._calculate_statistics(col_data)
                patterns = self._identify_patterns(col_data)
                
                # Generate dynamic tags based on statistical characteristics
                tags = []
                
                # Variability tags
                variability = patterns["variability_level"]
                tags.append(f"#{variability}-variability")
                
                # Distribution shape tags
                if "right_skewed" in patterns["patterns"]:
                    tags.append("#right-skewed-distribution")
                elif "left_skewed" in patterns["patterns"]:
                    tags.append("#left-skewed-distribution")
                
                # Outlier detection
                q1, q3 = stats["q1"], stats["q3"]
                iqr = stats["iqr"]
                outlier_low = q1 - 1.5 * iqr
                outlier_high = q3 + 1.5 * iqr
                
                outlier_count = len(col_data[(col_data < outlier_low) | (col_data > outlier_high)])
                if outlier_count > 0:
                    tags.append(f"#has-outliers-{outlier_count}")
                
                # Value range tags
                if stats["max"] - stats["min"] > 2 * stats["std"]:
                    tags.append("#wide-value-range")
                
                dynamic_tags[col] = {
                    "statistics": stats,
                    "patterns": patterns["patterns"],
                    "generated_tags": tags
                }
        
        return dynamic_tags
    
    def _analyze_spatial_correlations(self, features_df: pd.DataFrame) -> dict:
        """Analyze correlations between green space and other urban features"""
        green_space_cols = ['green_space_per_capita', 'avg_park_size', 'num_green_spaces']
        other_cols = [col for col in features_df.columns if col not in green_space_cols + ['neighborhood', 'id']]
        
        correlations = {}
        for green_col in green_space_cols:
            if green_col in features_df.columns:
                green_data = features_df[green_col].dropna()
                if len(green_data) > 0:
                    corr_results = {}
                    for other_col in other_cols:
                        if other_col in features_df.columns:
                            other_data = features_df[other_col].dropna()
                            if len(other_data) > 0 and len(green_data) == len(other_data):
                                try:
                                    correlation = green_data.corr(other_data)
                                    corr_results[other_col] = {
                                        "correlation": float(correlation),
                                        "strength": "strong" if abs(correlation) > 0.7 else "moderate" if abs(correlation) > 0.3 else "weak",
                                        "direction": "positive" if correlation > 0 else "negative"
                                    }
                                except:
                                    corr_results[other_col] = {"error": "Could not calculate correlation"}
                    
                    correlations[green_col] = corr_results
        
        return correlations
    
    def _compare_neighborhoods(self, features_df: pd.DataFrame) -> dict:
        """Compare neighborhoods across multiple metrics with enhanced analysis"""
        comparisons = {}
        numeric_cols = ['green_space_per_capita', 'maintenance_score', 'avg_park_size', 'num_green_spaces']
        
        for col in numeric_cols:
            col_data = features_df[col].dropna()
            if len(col_data) > 0:
                stats = self._calculate_statistics(col_data)
                distribution = self._analyze_distribution(col_data)
                
                # Dynamic outlier detection
                q1, q3 = stats["q1"], stats["q3"]
                iqr = stats["iqr"]
                outlier_threshold_low = q1 - 1.5 * iqr
                outlier_threshold_high = q3 + 1.5 * iqr
                
                outliers_high = features_df[features_df[col] > outlier_threshold_high]
                outliers_low = features_df[features_df[col] < outlier_threshold_low]
                
                top_performers = features_df.nlargest(3, col)[['neighborhood', col]]
                bottom_performers = features_df.nsmallest(3, col)[['neighborhood', col]]
                
                comparisons[col] = {
                    "top_performers": top_performers.to_dict('records'),
                    "bottom_performers": bottom_performers.to_dict('records'),
                    "outliers_high": outliers_high[['neighborhood', col]].to_dict('records'),
                    "outliers_low": outliers_low[['neighborhood', col]].to_dict('records'),
                    "range": float(stats["max"] - stats["min"]),
                    "statistics": stats,
                    "distribution": distribution,
                    "outlier_thresholds": {
                        "low": float(outlier_threshold_low),
                        "high": float(outlier_threshold_high)
                    }
                }
        
        return {
            "neighborhood_comparisons": comparisons,
            "interpretation": "Enhanced comparison with dynamic outlier detection and statistical analysis"
        }