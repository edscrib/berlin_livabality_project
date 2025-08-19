# 🏗️ Segmentation System Programmer's Handbook

## 📋 Table of Contents
- [🏗️ Segmentation System Programmer's Handbook](#️-segmentation-system-programmers-handbook)
  - [📋 Table of Contents](#-table-of-contents)
  - [🎯 Overview](#-overview)
  - [🏛️ System Architecture](#️-system-architecture)
    - [Architecture Diagram](#architecture-diagram)
    - [Component Relationships](#component-relationships)
  - [🔧 7-Step Implementation Process](#-7-step-implementation-process)
    - [Step 1: Create Directory Structure](#step-1-create-directory-structure)
    - [Step 2: Define Database Schema](#step-2-define-database-schema)
    - [Step 3: Implement Data Loader](#step-3-implement-data-loader)
    - [Step 4: Create Feature Processor](#step-4-create-feature-processor)
    - [Step 5: Implement Segmentation Strategies](#step-5-implement-segmentation-strategies)
    - [Step 6: Configure Module Exports](#step-6-configure-module-exports)
    - [Step 7: Update Configuration](#step-7-update-configuration)
  - [📊 Example: Crime Statistics Implementation](#-example-crime-statistics-implementation)
    - [Directory Structure](#directory-structure)
    - [crime_statistics/\_\_init\_\_.py](#crime_statistics__init__py)
    - [crime_statistics/data_loader.py](#crime_statisticsdata_loaderpy)
    - [crime_statistics/feature_processor.py](#crime_statisticsfeature_processorpy)
    - [crime_statistics/rule_based_segmenter.py](#crime_statisticsrule_based_segmenterpy)
    - [crime_statistics/schema.md](#crime_statisticsschemamd)
  - [⚙️ Configuration Management](#️-configuration-management)
    - [segment_config.json Structure](#segment_configjson-structure)
    - [Environment Variables](#environment-variables)
  - [🧪 Testing Guidelines](#-testing-guidelines)
    - [Unit Testing](#unit-testing)
    - [Integration Testing](#integration-testing)
  - [🚀 Deployment Pipeline](#-deployment-pipeline)
    - [Pipeline Execution Flow](#pipeline-execution-flow)
  - [🔍 Troubleshooting](#-troubleshooting)
    - [Common Issues](#common-issues)
    - [Debugging Tips](#debugging-tips)
  - [📈 Best Practices](#-best-practices)
    - [Code Organization](#code-organization)
    - [Performance Optimization](#performance-optimization)
    - [Error Handling](#error-handling)
  - [🎨 Visualization Integration](#-visualization-integration)
    - [Heatmap Generation](#heatmap-generation)
    - [Network Graphs](#network-graphs)
  - [🔮 Future Enhancements](#-future-enhancements)

## 🎯 Overview

This handbook provides a comprehensive guide for adding new segmentation components to the neighborhood analysis system. The system follows a modular, extensible architecture inspired by the `green_spaces` implementation pattern.

## 🏛️ System Architecture

### Architecture Diagram

```mermaid
graph TB
    subgraph "Input Layer"
        DB[(Database)]
        Config[Configuration]
    end

    subgraph "Core Processing"
        Orchestrator[Orchestrator]
        
        subgraph "Component Modules"
            DataLoader[Data Loader]
            FeatureProcessor[Feature Processor]
            
            subgraph "Segmentation Strategies"
                RuleBased[Rule-Based]
                ML[Machine Learning]
                RAG[RAG]
                Gemini[Gemini]
            end
        end
    end

    subgraph "Output Layer"
        Results[Results Aggregator]
        Visualizations[Visualizations]
        DB_Output[(Output Database)]
    end

    DB --> DataLoader
    Config --> Orchestrator
    Orchestrator --> DataLoader
    DataLoader --> FeatureProcessor
    FeatureProcessor --> RuleBased
    FeatureProcessor --> ML
    FeatureProcessor --> RAG
    FeatureProcessor --> Gemini
    RuleBased --> Results
    ML --> Results
    RAG --> Results
    Gemini --> Results
    Results --> Visualizations
    Results --> DB_Output
```

### Component Relationships

| Component | Responsibility | Interface |
|-----------|----------------|-----------|
| **DataLoader** | Loads raw data from database | [`base.DataLoader`](segmentation/base.py:10) |
| **FeatureProcessor** | Processes raw data into features | [`base.FeatureProcessor`](segmentation/base.py:23) |
| **SegmentationStrategy** | Segments neighborhoods | [`base.SegmentationStrategy`](segmentation/base.py:31) |
| **Orchestrator** | Coordinates pipeline execution | [`orchestrator.SegmentationOrchestrator`](segmentation/orchestrator.py:13) |
| **ResultAggregator** | Combines results from strategies | [`base.ResultAggregator`](segmentation/base.py:55) |

## 🔧 7-Step Implementation Process

### Step 1: Create Directory Structure

```bash
segmentation/
└── your_component/          # snake_case component name
    ├── __init__.py          # Module exports
    ├── data_loader.py       # Data loading logic
    ├── feature_processor.py # Feature processing
    ├── rule_based_segmenter.py # Rule-based segmentation
    ├── ml_segmenter.py      # Machine learning segmentation  
    ├── gemini_segmenter.py  # Gemini-powered segmentation
    ├── rag_segmenter.py     # RAG-based segmentation
    ├── sql_queries.py       # SQL queries
    ├── schema.md           # Database schema documentation
    ├── README.md           # Component documentation
    └── rag_docs.json       # RAG knowledge base (optional)
```

### Step 2: Define Database Schema

Create [`schema.md`](segmentation/green_spaces/schema.md:1) with:

```markdown
# Your Component Schema Documentation

## Database Tables
### `your_table`
- `id`: Primary key
- `neighborhood_id`: Foreign key to neighborhoods
- `metric_1`: Description
- `metric_2`: Description
```

## Data Relationships
```mermaid
erDiagram
    YOUR_TABLE ||--o{ NEIGHBORHOODS : "located_in"
```

## Field Descriptions
| Field | Type | Description | Example |
|-------|------|-------------|---------|
| metric_1 | numeric | Description | 42 |


### Step 3: Implement Data Loader

Create [`data_loader.py`](segmentation/green_spaces/data_loader.py:1):

```python
from ..base import DataLoader
from .sql_queries import YOUR_COMPONENT_QUERY

class YourComponentDataLoader(DataLoader):
    """Data loader for your component"""
    
    @property
    def query(self) -> str:
        return YOUR_COMPONENT_QUERY
```

Create [`sql_queries.py`](segmentation/green_spaces/sql_queries.py:1):

```python
"""SQL queries for your component segmentation"""

YOUR_COMPONENT_QUERY = """
SELECT
    t.neighborhood,
    COUNT(t.id) AS total_items,
    AVG(t.metric_1) AS avg_metric,
    SUM(t.metric_2) AS total_metric
FROM your_database.your_table t
GROUP BY t.neighborhood
"""
```

### Step 4: Create Feature Processor

Create [`feature_processor.py`](segmentation/green_spaces/feature_processor.py:1):

```python
from typing import Dict, List
import pandas as pd
from ..base import FeatureProcessor

class YourComponentFeatureProcessor(FeatureProcessor):
    """Processes your component features"""
    
    def process_features(self, raw_data: pd.DataFrame) -> pd.DataFrame:
        features = raw_data.copy()
        
        # Add your feature calculations
        features['normalized_metric'] = (
            features['total_metric'] / 
            features['total_items'].replace(0, 1)
        )
        
        # Handle missing data
        features = features.fillna(0)
        
        return features
```

### Step 5: Implement Segmentation Strategies

#### Rule-Based Segmenter ([`rule_based_segmenter.py`](segmentation/green_spaces/rule_based_segmenter.py:1))

```python
from typing import Dict, List
import pandas as pd
from ..base import SegmentationStrategy

class YourComponentRuleBasedSegmenter(SegmentationStrategy):
    """Rule-based segmentation for your component"""
    
    def __init__(self, threshold_multiplier: float = 1.0):
        self.threshold_multiplier = threshold_multiplier
        
    def segment(self, features: pd.DataFrame) -> Dict[str, List[str]]:
        # Calculate medians
        median_metric = features['normalized_metric'].median()
        
        # Apply rules
        features['#high-metric'] = features['normalized_metric'] > median_metric
        features['#low-metric'] = features['normalized_metric'] < median_metric * 0.5
        
        # Convert to result dictionary
        result_dict = {}
        for _, row in features.iterrows():
            tags = []
            if row['#high-metric']:
                tags.append('#high-metric')
            if row['#low-metric']:
                tags.append('#low-metric')
            result_dict[row['neighborhood']] = tags
            
        return result_dict
```

#### ML Segmenter ([`ml_segmenter.py`](segmentation/green_spaces/ml_segmenter.py:1))

```python
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from ..base import SegmentationStrategy

class YourComponentMlSegmenter(SegmentationStrategy):
    """ML-based segmentation for your component"""
    
    def __init__(self, n_clusters: int = 3):
        self.n_clusters = n_clusters
        self.model = KMeans(n_clusters=n_clusters, random_state=42)
        self.scaler = StandardScaler()
        
    def segment(self, features: pd.DataFrame) -> Dict[str, List[str]]:
        # Select and scale features
        numeric_features = features[['normalized_metric', 'total_items']]
        scaled_features = self.scaler.fit_transform(numeric_features)
        
        # Cluster and generate tags
        clusters = self.model.fit_predict(scaled_features)
        return self._generate_tags(features, clusters)
    
    def _generate_tags(self, features, clusters):
        # Implement your tag generation logic
        neighborhood_tags = {}
        # ... tag generation code
        return neighborhood_tags
```

#### Gemini Segmenter ([`gemini_segmenter.py`](segmentation/green_spaces/gemini_segmenter.py:1))

```python
import pandas as pd
from ..base import GeminiSegmentationStrategy

class YourComponentGeminiSegmenter(GeminiSegmentationStrategy):
    """Gemini-powered segmentation for your component"""
    
    def __init__(self, n_clusters=3):
        super().__init__(n_clusters)
        
    def segment(self, features: pd.DataFrame) -> Dict[str, List[str]]:
        # Cluster and get Gemini tags
        numeric_features = features[['normalized_metric', 'total_items']]
        scaled_features = self.scaler.fit_transform(numeric_features)
        clusters = self.model.fit_predict(scaled_features)
        features['cluster'] = clusters
        
        cluster_summaries = features.groupby('cluster').median(numeric_only=True)
        cluster_tags = {}
        
        for cluster_id in range(self.n_clusters):
            summary = cluster_summaries.loc[cluster_id].to_dict()
            prompt = self._create_prompt(summary)
            llm_tags = self._get_gemini_tags(prompt)
            cluster_tags[cluster_id] = llm_tags
            
        return {
            row['neighborhood']: cluster_tags[row['cluster']]
            for _, row in features.iterrows()
        }
    
    def _create_prompt(self, cluster_summary: dict) -> str:
        return f"""
        Analyze these metrics for your component:
        - Normalized metric: {cluster_summary['normalized_metric']:.2f}
        - Total items: {cluster_summary['total_items']:.2f}
        
        Suggest 3-6 descriptive tags...
        """
```

#### RAG Segmenter ([`rag_segmenter.py`](segmentation/green_spaces/rag_segmenter.py:1))

```python
import pandas as pd
from ..base import SegmentationStrategy
from ..retriever import VectorRetriever
import json
import os

class YourComponentRagSegmenter(SegmentationStrategy):
    """RAG-based segmentation for your component"""
    
    def __init__(self):
        self.retriever = VectorRetriever()
        rag_file = os.path.join(os.path.dirname(__file__), 'rag_docs.json')
        if os.path.isfile(rag_file):
            with open(rag_file, 'r') as f:
                rag_docs = json.load(f)
                self.retriever.add_documents(rag_docs)
                
    def segment(self, features: pd.DataFrame) -> Dict[str, List[str]]:
        results = {}
        for _, row in features.iterrows():
            query = f"""
            Component characteristics:
            - Normalized metric: {row['normalized_metric']:.2f}
            - Total items: {row['total_items']:.2f}
            """
            context_docs = self.retriever.retrieve(query)
            tags = set()
            for doc in context_docs:
                tags.update(doc.get('tags', []))
            results[row['neighborhood']] = list(tags)
            
        return results
```

### Step 6: Configure Module Exports

Create [`__init__.py`](segmentation/green_spaces/__init__.py:1):

```python
from .data_loader import YourComponentDataLoader
from .feature_processor import YourComponentFeatureProcessor
from .rule_based_segmenter import YourComponentRuleBasedSegmenter
from .ml_segmenter import YourComponentMlSegmenter
from .gemini_segmenter import YourComponentGeminiSegmenter
from .rag_segmenter import YourComponentRagSegmenter

__all__ = [
    'YourComponentDataLoader',
    'YourComponentFeatureProcessor',
    'YourComponentRuleBasedSegmenter',
    'YourComponentMlSegmenter', 
    'YourComponentGeminiSegmenter',
    'YourComponentRagSegmenter'
]
```

### Step 7: Update Configuration

Update [`config/segment_config.json`](config/segment_config.json:1):

```json
{
  "tables": {
    "green_spaces": ["rule_based"],
    "your_component": ["rule_based", "ml", "rag"]
  }
}
```

## 📊 Example: Crime Statistics Implementation

### Directory Structure
```
segmentation/crime_statistics/
├── __init__.py
├── data_loader.py
├── feature_processor.py
├── rule_based_segmenter.py
├── ml_segmenter.py
├── gemini_segmenter.py
├── rag_segmenter.py
├── sql_queries.py
├── schema.md
├── README.md
└── rag_docs.json
```

### crime_statistics/__init__.py
```python
from .data_loader import CrimeStatisticsDataLoader
from .feature_processor import CrimeStatisticsFeatureProcessor
from .rule_based_segmenter import CrimeStatisticsRuleBasedSegmenter
from .ml_segmenter import CrimeStatisticsMlSegmenter
from .gemini_segmenter import CrimeStatisticsGeminiSegmenter
from .rag_segmenter import CrimeStatisticsRagSegmenter

__all__ = [
    'CrimeStatisticsDataLoader',
    'CrimeStatisticsFeatureProcessor',
    'CrimeStatisticsRuleBasedSegmenter',
    'CrimeStatisticsMlSegmenter',
    'CrimeStatisticsGeminiSegmenter', 
    'CrimeStatisticsRagSegmenter'
]
```

### crime_statistics/data_loader.py
```python
from ..base import DataLoader
from .sql_queries import CRIME_STATISTICS_QUERY

class CrimeStatisticsDataLoader(DataLoader):
    @property
    def query(self) -> str:
        return CRIME_STATISTICS_QUERY
```

### crime_statistics/feature_processor.py
```python
from typing import Dict, List
import pandas as pd
from ..base import FeatureProcessor

class CrimeStatisticsFeatureProcessor(FeatureProcessor):
    def process_features(self, raw_data: pd.DataFrame) -> pd.DataFrame:
        features = raw_data.copy()
        features['crime_rate_per_1000'] = (
            features['total_crimes'] / 
            (features['population'] / 1000).replace(0, 1)
        )
        return features.fillna(0)
```

### crime_statistics/rule_based_segmenter.py
```python
from typing import Dict, List
import pandas as pd
from ..base import SegmentationStrategy

class CrimeStatisticsRuleBasedSegmenter(SegmentationStrategy):
    def __init__(self, threshold_multiplier: float = 1.0):
        self.threshold_multiplier = threshold_multiplier
        
    def segment(self, features: pd.DataFrame) -> Dict[str, List[str]]:
        median_rate = features['crime_rate_per_1000'].median()
        
        result_dict = {}
        for _, row in features.iterrows():
            tags = []
            if row['crime_rate_per_1000'] > median_rate * 1.5:
                tags.append('#high-crime')
            elif row['crime_rate_per_1000'] < median_rate * 0.5:
                tags.append('#low-crime')
            result_dict[row['neighborhood']] = tags
            
        return result_dict
```

### crime_statistics/schema.md
```markdown
# Crime Statistics Schema

## Database Tables
### `crime_statistics`
- `id`: Primary key
- `neighborhood`: Neighborhood name
- `crime_type`: Type of crime
- `incident_count`: Number of incidents
- `year`: Year of data

## Data Relationships
```mermaid
erDiagram
    CRIME_STATISTICS ||--o{ NEIGHBORHOODS : "occurred_in"
```
```

## ⚙️ Configuration Management

### segment_config.json Structure
```json
{
  "tables": {
    "component_name": ["strategy1", "strategy2"],
    "green_spaces": ["rule_based", "ml"],
    "crime_statistics": ["rule_based", "rag"]
  }
}
```

### Environment Variables
```bash
# Required
DB_URL=postgresql://user:password@host:port/database
GEMINI_API_KEY=your_gemini_api_key_here

# Optional
SEGMENT_CONFIG=config/segment_config.json
VISUALIZATION_PATH=viz/
```

## 🧪 Testing Guidelines

### Unit Testing
```python
import pytest
import pandas as pd
from your_component.feature_processor import YourComponentFeatureProcessor

def test_feature_processor():
    """Test feature processing logic"""
    processor = YourComponentFeatureProcessor()
    test_data = pd.DataFrame({
        'total_metric': [100, 200, 0],
        'total_items': [10, 20, 0]
    })
    
    result = processor.process_features(test_data)
    assert 'normalized_metric' in result.columns
    assert result['normalized_metric'].iloc[0] == 10.0
```

### Integration Testing
```python
def test_full_pipeline_integration():
    """Test complete pipeline integration"""
    orchestrator = SegmentationOrchestrator("sqlite:///:memory:")
    orchestrator.add("your_component", ["rule_based"])
    
    # Mock data or use test database
    results = orchestrator.run_pipeline()
    assert not results.empty
    assert 'your_component' in results['table_name'].values
```

## 🚀 Deployment Pipeline

### Pipeline Execution Flow
```mermaid
sequenceDiagram
    participant User
    participant Pipeline
    participant Orchestrator
    participant DB
    participant Strategies
    
    User->>Pipeline: Execute run_analysis_pipeline.py
    Pipeline->>Orchestrator: Initialize with DB_URL
    Orchestrator->>DB: Load configuration
    Orchestrator->>DB: Execute data loaders
    DB-->>Orchestrator: Return raw data
    Orchestrator->>Strategies: Process features & segment
    Strategies-->>Orchestrator: Return segmentation results
    Orchestrator->>Pipeline: Aggregate results
    Pipeline->>User: Return final results + visualizations
```

## 🔍 Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| **ClassNotFoundError** | Check `__init__.py` exports and naming conventions |
| **Database Connection** | Verify DB_URL environment variable |
| **Gemini API Errors** | Check GEMINI_API_KEY and internet connection |
| **Empty Results** | Verify SQL query returns data and feature calculations |
| **Memory Issues** | Use smaller batch sizes or optimize queries |

### Debugging Tips
```python
# Enable detailed logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Debug SQL queries
print(your_data_loader.query)

# Inspect intermediate results
print(features.head())
print("Medians:", features.median())
```

## 📈 Best Practices

### Code Organization
- ✅ Use consistent naming: `YourComponentDataLoader`, `your_component`
- ✅ Follow single responsibility principle for each class
- ✅ Document all public methods with docstrings
- ✅ Use type hints for better IDE support

### Performance Optimization
```python
# Use vectorized operations instead of loops
# Good: Vectorized
features['normalized'] = features['total'] / features['count']

# Bad: Looping
for idx, row in features.iterrows():
    features.loc[idx, 'normalized'] = row['total'] / row['count']
```

### Error Handling
```python
def robust_segment(self, features: pd.DataFrame):
    try:
        return self.segment(features)
    except Exception as e:
        logging.error(f"Segmentation failed: {e}")
        # Return fallback results
        return {n: ['#error-fallback'] for n in features['neighborhood']}
```

## 🎨 Visualization Integration

### Heatmap Generation
The system automatically generates heatmaps showing tag distribution across neighborhoods:

```python
# Heatmap shows which tags apply to which neighborhoods
# Blue cells = tag present, White cells = tag absent
```

### Network Graphs
Network visualizations show relationships between neighborhoods and tags:

```python
# Nodes: neighborhoods (blue) and tags (salmon)
# Edges: connections between neighborhoods and their tags
# Layout: Force-directed for clear relationship visualization
```

## 🔮 Future Enhancements

### Planned Features
- **Real-time Updates**: Streaming data integration
- **Advanced ML**: Deep learning models for segmentation
- **Custom Tagging**: User-defined tag rules
- **API Endpoints**: RESTful API for segmentation results
- **Dashboard**: Web-based visualization dashboard

### Extension Points
```python
# Custom segmentation strategies
class CustomSegmentationStrategy(SegmentationStrategy):
    def segment(self, features: pd.DataFrame) -> Dict[str, List[str]]:
        # Implement your custom logic
        pass

# Additional data sources
class CustomDataLoader(DataLoader):
    @property
    def query(self) -> str:
        # Custom SQL or API integration
        return "CUSTOM_QUERY"
```

---

## 📞 Support & Resources

- **Documentation**: Check individual component README.md files
- **Examples**: Refer to `green_spaces` implementation as reference
- **Issues**: Use GitHub issues for bug reports and feature requests
- **Contributing**: Follow established patterns and naming conventions

## 🎯 Quick Start Checklist

- [ ] Create component directory structure
- [ ] Implement DataLoader with SQL query
- [ ] Create FeatureProcessor for data transformation
- [ ] Implement at least one SegmentationStrategy
- [ ] Configure `__init__.py` exports
- [ ] Update `segment_config.json`
- [ ] Test with sample data
- [ ] Document in README.md
- [ ] Verify visualization generation

---

*This handbook is maintained and updated regularly. Last updated: 2025-08-19*