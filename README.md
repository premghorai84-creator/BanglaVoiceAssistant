# Bangla Voice Assistant

এটি একটি Kivy/KivyMD Android voice-assistant starter project।

## কী আছে
- বাংলা `bn-BD` speech recognition
- বাংলা TTS
- YouTube খোলা
- Google/Chrome browser খোলা
- WhatsApp খোলা
- Android Settings খোলা
- PyJNIus দিয়ে Android Intent integration

## APK বানানো
Linux/WSL-এ Buildozer ইনস্টল করে:

    buildozer -v android debug

প্রথম build-এ Android SDK/NDK ও অন্যান্য dependency download হতে সময় লাগতে পারে।

## গুরুত্বপূর্ণ
`SpeechRecognition + PyAudio` Android-এ সব পরিবেশে সরাসরি কাজ নাও করতে পারে। Production APK-এর জন্য Android SpeechRecognizer API ব্যবহার করা আরও নির্ভরযোগ্য। এই project-টি সেই architecture-এ upgrade করার ভিত্তি হিসেবে তৈরি করা হয়েছে।

মেয়ের বাংলা voice নিশ্চিত করতে ফোনের Android Text-to-Speech settings-এ Bengali language এবং available female voice নির্বাচন করতে হবে। অ্যাপ নিজে কোনো নির্দিষ্ট voice-এর availability নিশ্চিত করতে পারে না।
