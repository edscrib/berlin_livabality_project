from abc import ABC, abstractmethod
from typing import Dict, List
import pandas as pd
import numpy as np
from langchain.agents import AgentExecutor, create_react_agent
from langchain.tools import Tool
from langchain import hub
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from .base import GeminiSegmentationStrategy

class ReactSegmentationStrategy(GeminiSegmentationStrategy):
    """Base class for ReAct agent-based segmentation strategies"""
    
    def __init__(self, tools, n_clusters=3):
        # Initialize Gemini LLM through parent class
        super().__init__(n_clusters=n_clusters)
        self.tools = tools
        # Create LangChain compatible Gemini LLM
        self.langchain_llm = self._create_langchain_gemini()
        self.agent_executor = self._create_agent_executor()
    
    def _create_langchain_gemini(self):
        """Create LangChain compatible Gemini LLM instance"""
        api_key = self.get_api_key()
        return ChatGoogleGenerativeAI(
            model="gemini-2.5-flash-lite",
            google_api_key=api_key,
            temperature=0.1
        )
    
    def _create_agent_executor(self):
        """Create ReAct agent executor with custom prompt"""
        prompt = self._get_agent_prompt()
        agent = create_react_agent(self.langchain_llm, self.tools, prompt)
        return AgentExecutor(agent=agent, tools=self.tools, verbose=True)
    
    def _get_agent_prompt(self) -> PromptTemplate:
        """Get customized ReAct prompt for segmentation tasks"""
        return PromptTemplate.from_template("""
You are an expert urban analyst specializing in neighborhood segmentation. 
Your task is to analyze neighborhood data and generate descriptive hashtags.

Available tools: {tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought:{agent_scratchpad}
""")
    
    @abstractmethod
    def _create_analysis_prompt(self, features: pd.DataFrame) -> str:
        """Create the analysis prompt for the agent"""
        pass
    
    def segment(self, features: pd.DataFrame) -> Dict[str, List[str]]:
        """Segment neighborhoods using ReAct agent reasoning"""
        analysis_prompt = self._create_analysis_prompt(features)
        
        try:
            result = self.agent_executor.invoke({
                "input": analysis_prompt,
                "chat_history": []
            })
            
            # Parse agent output to extract tags
            return self._parse_agent_output(result["output"], features)
            
        except Exception as e:
            print(f"ReAct agent error: {e}")
            return self._get_fallback_tags(features)
    
    def _parse_agent_output(self, output: str, features: pd.DataFrame) -> Dict[str, List[str]]:
        """Parse agent output to extract neighborhood tags"""
        # Default implementation - override in subclasses
        tags = output.strip().split(",")
        normalized_tags = [self._normalize_tag(tag) for tag in tags if tag.strip()]
        
        # Assign same tags to all neighborhoods (override for cluster-specific logic)
        return {row['neighborhood']: normalized_tags for _, row in features.iterrows()}
    
    
    # Common statistical tools that can be reused across modules
    def _calculate_statistics(self, data: pd.Series) -> dict:
        """Calculate descriptive statistics for numerical data (reusable)"""
        return {
            "mean": float(data.mean()),
            "median": float(data.median()),
            "std": float(data.std()),
            "min": float(data.min()),
            "max": float(data.max()),
            "count": int(len(data)),
            "q1": float(data.quantile(0.25)),
            "q3": float(data.quantile(0.75)),
            "iqr": float(data.quantile(0.75) - data.quantile(0.25))
        }
    
    def _analyze_distribution(self, data: pd.Series) -> dict:
        """Analyze data distribution patterns (reusable)"""
        stats = self._calculate_statistics(data)
        
        # Dynamic threshold calculation
        mean = stats["mean"]
        std = stats["std"]
        q1 = stats["q1"]
        q3 = stats["q3"]
        
        return {
            "statistics": stats,
            "outlier_threshold_low": float(q1 - 1.5 * (q3 - q1)),
            "outlier_threshold_high": float(q3 + 1.5 * (q3 - q1)),
            "skewness": float(data.skew()),
            "kurtosis": float(data.kurtosis()),
            "distribution_type": self._classify_distribution(data)
        }
    
    def _classify_distribution(self, data: pd.Series) -> str:
        """Classify data distribution type (reusable)"""
        skewness = data.skew()
        if abs(skewness) > 1:
            return "highly_skewed"
        elif abs(skewness) > 0.5:
            return "moderately_skewed"
        else:
            return "approximately_normal"
    
    def _compare_to_reference(self, data: pd.Series, reference_data: pd.Series = None) -> dict:
        """Compare data to reference distribution (reusable)"""
        if reference_data is None:
            reference_data = data
            
        stats = self._calculate_statistics(data)
        ref_stats = self._calculate_statistics(reference_data)
        
        return {
            "current_stats": stats,
            "reference_stats": ref_stats,
            "comparison": {
                "mean_difference": float(stats["mean"] - ref_stats["mean"]),
                "mean_ratio": float(stats["mean"] / ref_stats["mean"]) if ref_stats["mean"] != 0 else float('inf'),
                "std_ratio": float(stats["std"] / ref_stats["std"]) if ref_stats["std"] != 0 else float('inf'),
                "effect_size": float((stats["mean"] - ref_stats["mean"]) / ref_stats["std"]) if ref_stats["std"] != 0 else float('inf')
            }
        }
    
    def _identify_patterns(self, data: pd.Series) -> dict:
        """Identify patterns and trends in data (reusable)"""
        stats = self._calculate_statistics(data)
        
        # Dynamic pattern detection
        patterns = []
        if stats["std"] / stats["mean"] < 0.1:
            patterns.append("low_variability")
        if stats["skewness"] > 1:
            patterns.append("right_skewed")
        elif stats["skewness"] < -1:
            patterns.append("left_skewed")
        if stats["kurtosis"] > 3:
            patterns.append("leptokurtic")
        elif stats["kurtosis"] < 3:
            patterns.append("platykurtic")
            
        return {
            "statistics": stats,
            "patterns": patterns,
            "variability_level": "high" if stats["std"] / stats["mean"] > 0.5 else "medium" if stats["std"] / stats["mean"] > 0.2 else "low"
        }