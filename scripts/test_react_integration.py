#!/usr/bin/env python3
"""
Test script to verify ReAct agent integration with existing orchestrator
"""

import pandas as pd
import numpy as np
from segmentation.green_spaces.react_segmenter import GreenSpacesReactSegmenter

def create_test_data():
    """Create sample green spaces data for testing"""
    neighborhoods = ['Downtown', 'Suburbia', 'UrbanCore', 'GreenBelt', 'MixedUse']
    
    data = {
        'neighborhood': neighborhoods,
        'green_space_per_capita': [8.5, 12.2, 4.3, 18.7, 6.8],
        'maintenance_score': [7.8, 8.9, 5.2, 9.1, 6.5],
        'avg_park_size': [3.2, 5.8, 2.1, 7.4, 4.3],
        'num_green_spaces': [15, 22, 8, 28, 12]
    }
    
    return pd.DataFrame(data)

def test_react_segmenter():
    """Test the ReAct segmenter with sample data"""
    print("Testing GreenSpacesReactSegmenter integration...")
    
    # Create test data
    test_features = create_test_data()
    print(f"Test data shape: {test_features.shape}")
    print("Sample data:")
    print(test_features.head())
    
    # Initialize segmenter
    try:
        segmenter = GreenSpacesReactSegmenter(n_clusters=3)
        print("✓ ReAct segmenter initialized successfully")
        
        # Test segmentation
        results = segmenter.segment(test_features)
        print("✓ Segmentation completed")
        
        # Display results
        print("\nSegmentation Results:")
        for neighborhood, tags in results.items():
            print(f"{neighborhood}: {tags}")
            
        return True
        
    except Exception as e:
        print(f"✗ Error during testing: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_backward_compatibility():
    """Test that ReAct segmenter follows SegmentationStrategy interface"""
    from segmentation.base import SegmentationStrategy
    
    segmenter = GreenSpacesReactSegmenter()
    
    # Check if it implements the required interface
    assert hasattr(segmenter, 'segment'), "Missing segment method"
    assert callable(getattr(segmenter, 'segment')), "segment must be callable"
    
    # Test method signature
    import inspect
    sig = inspect.signature(segmenter.segment)
    assert 'features' in sig.parameters, "segment method must accept features parameter"
    
    print("✓ Backward compatibility verified")
    return True

if __name__ == "__main__":
    print("=" * 60)
    print("ReAct Agent Integration Test")
    print("=" * 60)
    
    success = True
    
    # Run tests
    success &= test_backward_compatibility()
    print()
    success &= test_react_segmenter()
    
    print("\n" + "=" * 60)
    if success:
        print("✓ All tests passed! ReAct agent integration is working.")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Set GEMINI_API_KEY environment variable")
        print("3. Add 'react' to segment_types in your config")
    else:
        print("✗ Some tests failed. Check the implementation.")
    print("=" * 60)