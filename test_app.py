import requests
import sys

print("=" * 60)
print("Testing Flask PDF AI Tutor Application")
print("=" * 60)

# Test 1: GET request to homepage
print("\n[Test 1] GET / - Loading homepage")
try:
    response = requests.get("http://127.0.0.1:5000/", timeout=5)
    print(f"✅ Status Code: {response.status_code}")
    print(f"✅ Response Length: {len(response.text)} bytes")
    if "PDF AI Tutor" in response.text:
        print("✅ HTML contains 'PDF AI Tutor' title")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 2: POST request with PDF upload
print("\n[Test 2] POST / - Upload PDF and ask question")
try:
    with open("test_document.pdf", "rb") as pdf_file:
        files = {"pdf": pdf_file}
        data = {"question": "What is machine learning?"}
        response = requests.post(
            "http://127.0.0.1:5000/",
            files=files,
            data=data,
            timeout=30
        )
    print(f"✅ Status Code: {response.status_code}")
    
    if response.status_code == 200:
        print("✅ POST request successful")
        if "Answer" in response.text or "answer" in response.text.lower():
            print("✅ Response contains answer content")
        else:
            print("⚠️ Response may not contain expected answer content")
    else:
        print(f"❌ Unexpected status code: {response.status_code}")
        
except requests.exceptions.Timeout:
    print("⚠️ Request timeout - API may be slow or not responding")
except requests.exceptions.ConnectionError as e:
    print(f"❌ Connection Error: {e}")
except Exception as e:
    print(f"❌ Error: {type(e).__name__}: {e}")

print("\n" + "=" * 60)
print("Testing Complete")
print("=" * 60)
