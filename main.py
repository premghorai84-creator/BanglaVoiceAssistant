from kivy.lang import Builder
from kivymd.app import MDApp
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout

import os
import threading
import speech_recognition as sr

from jnius import autoclass

PythonActivity = autoclass("org.kivy.android.PythonActivity")
Context = autoclass("android.content.Context")
Intent = autoclass("android.content.Intent")
Uri = autoclass("android.net.Uri")
Settings = autoclass("android.provider.Settings")

try:
    TextToSpeech = autoclass("android.speech.tts.TextToSpeech")
except Exception:
    TextToSpeech = None


class BanglaVoiceAssistant(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Blue"
        self.tts = None

        layout = MDBoxLayout(
            orientation="vertical",
            padding=24,
            spacing=24,
        )

        self.status = MDLabel(
            text="বাংলায় কমান্ড দেওয়ার জন্য বোতামে চাপুন",
            halign="center",
            theme_text_color="Primary",
        )
        layout.add_widget(self.status)

        self.button = MDRaisedButton(
            text="🎤 কথা বলুন",
            pos_hint={"center_x": 0.5},
            on_release=self.start_voice,
        )
        layout.add_widget(self.button)

        return layout

    def start_voice(self, instance):
        self.status.text = "শুনছি..."
        threading.Thread(target=self.listen, daemon=True).start()

    def listen(self):
        recognizer = sr.Recognizer()
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=6, phrase_time_limit=8)

            command = recognizer.recognize_google(audio, language="bn-BD")

            self.status.text = f"আপনি বলেছেন: {command}"
            self.execute_command(command)

        except sr.WaitTimeoutError:
            self.status.text = "সময় শেষ। আবার বলুন।"
        except sr.UnknownValueError:
            self.status.text = "বাংলা কথাটি বুঝতে পারিনি। আবার বলুন।"
        except Exception as e:
            self.status.text = "ভয়েস ইনপুট চালু করা যায়নি।"

    def execute_command(self, command):
        c = command.lower().strip()

        if "ইউটিউব" in c or "youtube" in c:
            self.open_url("https://www.youtube.com")
            self.speak("ইউটিউব খুলছি।")

        elif "গুগল" in c or "ক্রোম" in c or "ব্রাউজার" in c:
            self.open_url("https://www.google.com")
            self.speak("ব্রাউজার খুলছি।")

        elif "হোয়াটসঅ্যাপ" in c or "whatsapp" in c:
            self.open_app("com.whatsapp")
            self.speak("হোয়াটসঅ্যাপ খুলছি।")

        elif "সেটিংস" in c or "settings" in c:
            intent = Intent(Settings.ACTION_SETTINGS)
            PythonActivity.mActivity.startActivity(intent)
            self.speak("সেটিংস খুলছি।")

        elif "ফ্ল্যাশ" in c or "টর্চ" in c:
            self.speak("টর্চের জন্য Android permission এবং camera API লাগবে।")

        elif "কল" in c:
            self.speak("কল করার আগে নম্বরটি দিতে হবে।")

        else:
            self.speak("এই কমান্ডটি এখনো যোগ করা হয়নি।")

    def open_url(self, url):
        intent = Intent(Intent.ACTION_VIEW, Uri.parse(url))
        PythonActivity.mActivity.startActivity(intent)

    def open_app(self, package_name):
        pm = PythonActivity.mActivity.getPackageManager()
        intent = pm.getLaunchIntentForPackage(package_name)
        if intent:
            PythonActivity.mActivity.startActivity(intent)
        else:
            self.speak("অ্যাপটি ফোনে ইনস্টল করা নেই।")

    def speak(self, text):
        # Android-এর default Bengali TTS ব্যবহার করার চেষ্টা।
        # ফোনে Bengali female voice ইনস্টল/নির্বাচিত থাকলে সেটিই ব্যবহার হবে।
        def worker():
            try:
                if self.tts is None and TextToSpeech is not None:
                    class Listener:
                        pass
                    self.tts = TextToSpeech(PythonActivity.mActivity, None)

                if self.tts:
                    Locale = autoclass("java.util.Locale")
                    self.tts.setLanguage(Locale("bn", "BD"))
                    self.tts.speak(text, TextToSpeech.QUEUE_FLUSH, None, "bn_assistant")
            except Exception:
                pass

        threading.Thread(target=worker, daemon=True).start()


if __name__ == "__main__":
    BanglaVoiceAssistant().run()
