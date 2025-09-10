#!/usr/bin/env python3
"""Test script for the modified GreenSpacesGeminiSegmenter"""

import pandas as pd
import sys
import os

# Add current directory to path
sys.path.insert(0, '.')

from segmentation.green_spaces.gemini_segmenter import GreenSpacesGeminiSegmenter

def test_gemini_segmenter():
    """Test the GreenSpacesGeminiSegmenter with sample data"""
    
    # Create sample test data
    test_data = pd.DataFrame({
        'neighborhood': ['Mitte', 'Kreuzberg', 'Prenzlauer Berg'],
        'green_space_per_capita': [25.5, 18.2, 32.1],
        'maintenance_score': [8.5, 7.2, 9.1],
        'avg_park_size': [12.3, 8.7, 15.6],
        'num_green_spaces': [15, 12, 18]
    })
    
    print("Testing GreenSpacesGeminiSegmenter...")
    print("Sample data:")
    print(test_data)
    print()
    
    # Test instantiation without API key (should fail gracefully)
    try:
        segmenter = GreenSpacesGeminiSegmenter(n_clusters=3)
        print("✗ Segmenter should not instantiate without API key")
        return False
    except ValueError as e:
        if "GEMINI_API_KEY" in str(e):
            print("✓ API key validation working correctly")
        else:
            print(f"✗ Unexpected error: {e}")
            return False
    except Exception as e:
        print(f"✗ Unexpected exception type: {e}")
        return False
    
    # Test with mock API key to test basic functionality
    os.environ['GEMINI_API_KEY'] = 'mock_key_for_testing'
    
    try:
        segmenter = GreenSpacesGeminiSegmenter(n_clusters=3)
        print("✓ Segmenter instantiated successfully with mock API key")
        
        # Test segment method structure
        result = segmenter.segment(test_data)
        print("✓ Segment method executed successfully")
        print(f"Result type: {type(result)}")
        print(f"Result keys: {list(result.keys())}")
        
        # Verify structure
        if not isinstance(result, dict):
            print("✗ Result should be a dictionary")
            return False
            
        if set(result.keys()) != set(['Mitte', 'Kreuzberg', 'Prenzlauer Berg']):
            print("✗ Result keys don't match input neighborhoods")
            return False
            
        for neighborhood, tags in result.items():
            if not isinstance(tags, list):
                print(f"✗ Tags for {neighborhood} should be a list")
                return False
            print(f"  {neighborhood}: {tags}")
        
        print()
        return True
        
    except Exception as e:
        print(f"✗ Error during testing: {e}")
        return False
    finally:
        # Clean up mock environment variable
        if 'GEMINI_API_KEY' in os.environ:
            del os.environ['GEMINI_API_KEY']

if __name__ == "__main__":
    success = test_gemini_segmenter()
    if success:
        print("✓ All tests passed! The GreenSpacesGeminiSegmenter has been successfully modified.")
        print("Note: Actual Gemini API calls require GEMINI_API_KEY environment variable.")
    else:
        print("✗ Some tests failed.")
        sys.exit(1)