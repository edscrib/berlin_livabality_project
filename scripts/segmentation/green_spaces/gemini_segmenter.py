import pandas as pd
from segmentation.base import GeminiSegmentationStrategy

class GreenSpacesGeminiSegmenter(GeminiSegmentationStrategy):
    def __init__(self, n_clusters=3):
        super().__init__(n_clusters=n_clusters)


    def segment(self, features: pd.DataFrame):
        # Use the actual feature values for each neighborhood instead of clustering
        neighborhood_tags = {}
        
        # Generate Gemini-powered tags for each neighborhood based on its actual data
        for _, row in features.iterrows():
            neighborhood = row['neighborhood']
            # Extract the numeric features for this neighborhood
            summary = {
                'green_space_per_capita': row['green_space_per_capita'],
                'maintenance_score': row['maintenance_score'],
                'avg_park_size': row['avg_park_size'],
                'num_green_spaces': row['num_green_spaces']
            }
            
            prompt = self._create_prompt(summary)
            llm_tags = self._get_gemini_tags(prompt)
            neighborhood_tags[neighborhood] = llm_tags

        return neighborhood_tags

    def _create_prompt(self, neighborhood_summary: dict) -> str:
        """Generate a prompt for Gemini with neighborhood statistics"""
        return f"""
        Analyze these green space statistics for a neighborhood:

        Neighborhood Profile:
        - Green space per capita: {neighborhood_summary['green_space_per_capita']:.2f}
        - Maintenance score: {neighborhood_summary['maintenance_score']:.2f}
        - Average park size: {neighborhood_summary['avg_park_size']:.2f}
        - Number of green spaces: {neighborhood_summary['num_green_spaces']:.2f}

        Suggest 3-6 hyphenated tags (e.g., 'well-maintained') that:
        1. Reflect the quantitative characteristics
        2. Are descriptive and meaningful
        3. Are specific to this neighborhood's green space profile

        Return ONLY comma-separated tags, nothing else:
        """

