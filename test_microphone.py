"""
Quick test script to verify microphone and speech recognition are working.
Run this to troubleshoot audio issues.
"""
import sys
import speech_recognition as sr

def test_microphone():
    print("=" * 50)
    print("Microphone and Speech Recognition Test")
    print("=" * 50)
    
    # Test 1: Check PyAudio
    try:
        import pyaudio
        p = pyaudio.PyAudio()
        device_count = p.get_device_count()
        print(f"✅ PyAudio is installed")
        print(f"   Found {device_count} audio devices")
        
        # List input devices
        print("\n microphone devices:")
        for i in range(device_count):
            info = p.get_device_info_by_index(i)
            if info['maxInputChannels'] > 0:
                print(f"   Device {i}: {info['name']} (Channels: {info['maxInputChannels']})")
        p.terminate()
    except ImportError:
        print("❌ PyAudio is NOT installed")
        return False
    except Exception as e:
        print(f"❌ Error checking PyAudio: {e}")
        return False
    
    # Test 2: Check SpeechRecognition
    try:
        r = sr.Recognizer()
        print("\n✅ SpeechRecognition library is available")
    except Exception as e:
        print(f"❌ Error with SpeechRecognition: {e}")
        return False
    
    # Test 3: Try to access microphone
    print("\n🎤 Testing microphone access...")
    try:
        with sr.Microphone() as source:
            print("   ✅ Microphone opened successfully")
            print("   Adjusting for ambient noise (this may take a few seconds)...")
            r.adjust_for_ambient_noise(source, duration=1)
            print("   ✅ Ambient noise adjustment complete")
    except Exception as e:
        print(f"   ❌ Error accessing microphone: {e}")
        print("\n💡 Troubleshooting tips:")
        print("   1. Check Windows microphone permissions:")
        print("      Settings > Privacy > Microphone > Allow apps to access your microphone")
        print("   2. Make sure your microphone is connected and set as default")
        print("   3. Try running this script as Administrator")
        return False
    
    # Test 4: Try recording (optional - user can skip)
    print("\n🎙️  Ready to test recording...")
    response = input("   Would you like to test recording now? (y/n): ").strip().lower()
    
    if response == 'y':
        try:
            print("   Listening... Speak now (you have 5 seconds)...")
            with sr.Microphone() as source:
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
            print("   ✅ Audio recorded!")
            
            print("   Processing speech...")
            try:
                text = r.recognize_google(audio)
                print(f"   ✅ Speech recognized: \"{text}\"")
                return True
            except sr.UnknownValueError:
                print("   ⚠️  Could not understand audio")
                return False
            except sr.RequestError as e:
                print(f"   ❌ Error with speech recognition service: {e}")
                print("   (This might be an internet connection issue)")
                return False
        except sr.WaitTimeoutError:
            print("   ⚠️  No speech detected within timeout")
            return False
        except Exception as e:
            print(f"   ❌ Error during recording: {e}")
            return False
    else:
        print("   Test skipped")
        return True

if __name__ == "__main__":
    success = test_microphone()
    print("\n" + "=" * 50)
    if success:
        print("✅ All tests passed! Microphone should work in the app.")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
    print("=" * 50)
    input("\nPress Enter to exit...")

