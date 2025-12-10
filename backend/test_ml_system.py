"""
Test script for ML recommendation system
Verifies that the ML models work correctly and provide sensible recommendations
"""
import sys
sys.path.append('ml')

from ml_recommender import MLRecommender

def test_ml_recommender():
    """Test ML recommender with various scenarios"""
    print("="*60)
    print("TESTING ML RECOMMENDATION SYSTEM")
    print("="*60 + "\n")
    
    # Initialize recommender
    print("1. Loading ML models...")
    recommender = MLRecommender()
    print("   ✓ Models loaded\n")
    
    # Test cases
    test_cases = [
        {
            'name': 'Young adult with mild stress',
            'data': {
                'condition': 'stress',
                'age': 25,
                'gender': 'male',
                'severity': 'mild',
                'has_bp': 0,
                'has_diabetes': 0,
                'bmi_category': 'normal',
                'activity_level': 'moderate',
                'time_available': 30
            }
        },
        {
            'name': 'Female with PCOD',
            'data': {
                'condition': 'pcod',
                'age': 28,
                'gender': 'female',
                'severity': 'moderate',
                'has_bp': 0,
                'has_diabetes': 0,
                'bmi_category': 'overweight',
                'activity_level': 'sedentary',
                'time_available': 20
            }
        },
        {
            'name': 'Senior with back pain and BP',
            'data': {
                'condition': 'back pain',
                'age': 52,
                'gender': 'male',
                'severity': 'moderate',
                'has_bp': 1,
                'has_diabetes': 0,
                'bmi_category': 'normal',
                'activity_level': 'moderate',
                'time_available': 15
            }
        },
        {
            'name': 'Adult with knee pain',
            'data': {
                'condition': 'knee pain',
                'age': 42,
                'gender': 'female',
                'severity': 'severe',
                'has_bp': 0,
                'has_diabetes': 1,
                'bmi_category': 'obese',
                'activity_level': 'sedentary',
                'time_available': 10
            }
        },
        {
            'name': 'Young adult - regular exercise',
            'data': {
                'condition': 'regular exercise',
                'age': 22,
                'gender': 'male',
                'severity': 'mild',
                'has_bp': 0,
                'has_diabetes': 0,
                'bmi_category': 'normal',
                'activity_level': 'active',
                'time_available': 45
            }
        }
    ]
    
    # Run tests
    for i, test in enumerate(test_cases, 1):
        print(f"{i}. TEST: {test['name']}")
        print(f"   User: {test['data']['age']}y {test['data']['gender']}, {test['data']['condition']} ({test['data']['severity']})")
        print(f"   Health: BP={test['data']['has_bp']}, Diabetes={test['data']['has_diabetes']}")
        
        rec, confidence = recommender.predict(test['data'])
        
        if rec:
            print(f"   ✓ Recommendation received (Confidence: {confidence:.2%})")
            print(f"     - Yoga: {rec['yogapose']} (Category: {rec['yoga_category']})")
            print(f"     - Exercise: {rec['exercise']} (Category: {rec['exercise_category']})")
            print(f"     - Ayurveda: {rec['ayurveda_tip']} (Category: {rec['ayurveda_category']})")
            print(f"     - Method: {rec['method']}")
            
            # Verify safety
            if test['data']['has_bp'] == 1:
                if 'shirshasana' in rec['yogapose'] or 'sarvangasana' in rec['yogapose']:
                    print(f"     ⚠️ WARNING: Unsafe pose for BP patient!")
                else:
                    print(f"     ✓ Safe for BP patient")
        else:
            print(f"   ✗ No recommendation (Confidence: {confidence:.2%})")
        
        print()
    
    print("="*60)
    print("TESTING COMPLETE")
    print("="*60)

if __name__ == '__main__':
    test_ml_recommender()
