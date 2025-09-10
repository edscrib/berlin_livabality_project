# Green Spaces Segmentation Module

## 🌳 Green Space Labels
### 🔍 Label Categories
The module generates the following tags for neighborhoods based on their green spaces:

- **Maintenance Quality**:
  - `#well-maintained`: Above median maintenance score
  - `#needs-attention`: Below 70% of median maintenance score

- **Park Size**:
  - `#large-park`: Above median average park size

- **Space Availability**:
  - `#spacious`: Above median green space per capita
  - `#crowded`: Below 50% of median green space per capita

- **Quantity**:
  - `#many-parks`: Above median number of green spaces

## 🛠 Implementation Details
### Data Processing
1. Pulls from `test_berlin_data.green_spaces` joined with regional statistics
2. Calculates key metrics:
   - Number of green spaces per neighborhood
   - Total and average green area
   - Years since last renovation
   - Green space per capita (using population data)

### Segmentation Approaches
#### Rule-Based
- Uses fixed thresholds based on median values
- Configurable threshold multiplier for adjusting sensitivity
- Generates consistent tags based on simple comparisons

#### Machine Learning (KMeans)
- Clusters neighborhoods based on:
  - Green space per capita
  - Maintenance score
  - Average park size
  - Number of green spaces
- Generates dynamic tags based on feature comparisons to global medians

#### RAG (Retrieval-Augmented Generation)
- Uses vector similarity to match neighborhoods with pre-defined examples
- Retrieves relevant tags from knowledge base (rag_docs.json)
- Good for incorporating expert knowledge

#### Gemini-Powered
- Uses actual neighborhood data values with LLM analysis
- Generates descriptive tags based on individual neighborhood characteristics
- Provides neighborhood-specific insights without clustering

## 📊 Usage
```python
# For data loading
from segmentation.green_spaces.data_loader import GreenSpacesDataLoader
loader = GreenSpacesDataLoader()
features_df = loader.load_data()

# For rule-based segmentation
from segmentation.green_spaces.rule_based_segmenter import GreenSpacesRuleBasedSegmenter
rule_segmenter = GreenSpacesRuleBasedSegmenter(threshold_multiplier=1.0)  # Adjust sensitivity
rule_tags = rule_segmenter.segment(features_df)

# For ML-based segmentation
from segmentation.green_spaces.ml_segmenter import GreenSpacesMLSegmenter
ml_segmenter = GreenSpacesMLSegmenter(n_clusters=3)
ml_tags = ml_segmenter.segment(features_df)

# For RAG-based segmentation
from segmentation.green_spaces.rag_segmenter import GreenSpacesRagSegmenter
rag_segmenter = GreenSpacesRagSegmenter()
rag_tags = rag_segmenter.segment(features_df)

# For Gemini-powered segmentation
from segmentation.green_spaces.gemini_segmenter import GreenSpacesGeminiSegmenter
gemini_segmenter = GreenSpacesGeminiSegmenter(n_clusters=3)
gemini_tags = gemini_segmenter.segment(features_df)
```

## ⚠️ Edge Cases
- Handles neighborhoods with no green spaces (returns empty tags)
- Adjusts for varying population sizes in per-capita calculations
- Uses COALESCE to avoid division by zero in population calculations
- Gracefully handles missing data in feature calculations