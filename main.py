import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random


words = {
    "kolay": ["kedi", "köpek", "elma", "süt", "güneş"],
    "orta": ["muz", "okul", "arkadaş", "pencere", "sarı"],
    "zor": ["teknoloji", "üniversite", "bilgi", "telaffuz", "hayal gücü"]
}
input_level = input("Hangi zorluk seviyesinde kelimelerle çalışmak istersiniz? (kolay, orta, zor): ").lower()
random.choice(words[input_level])
if input_level in words:
    hata_sayisi = 0 # Hata sayısını sıfırla
    print(f"Seçtiğiniz zorluk seviyesine göre kelimeler: {', '.join(words[input_level])}")
while hata_sayisi < 3: # Hata 3 olana kadar aşağıdaki her şeyi tekrar et

    duration = 5  # kayıt saniyeleri
    sample_rate = 44100
    secilen_kelime = random.choice(words[input_level])
    print("Bu kelimenin ingilizcesini söyleyin: " + secilen_kelime)
    recording = sd.rec(
    int(duration * sample_rate), # kaydedilecek örnek sayısı
    samplerate=sample_rate,      # örnekleme hızı
    channels=1,                  # 1, mono kayıt anlamına gelir.
    dtype="int16")               # kayıtlı örnekler için veri türü
    sd.wait()  # kayıt bitene kadar beklemek
    wav.write("output.wav", sample_rate, recording)
    print("Kayıt tamamlandı, şimdi tanıma işlemi devam ediyor...")
    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)
        # Google Speech Recognition servisini kullanarak sesi Türkçe (tr) metne çevirir
        text = recognizer.recognize_google(audio, language="en-US")
        print("📝 Şunu söylediniz:", text)
        # bir değişkenle kelimeyi tut
        # textdeki değer rasgele seçim ile aynı mı kontrokl et aynı ise tebrik et
        translator = Translator()  # Çeviri yapacak olan aracı hazırlıyoruz
    # Seçilen Türkçe kelimeyi İngilizceye çevirip küçük harfe çeviriyoruz:
        dogru_cevap = translator.translate(secilen_kelime, src='tr', dest='en').text.lower()

    # Bilgisayarın hangi cevabı beklediğini ekrana yazdırıyoruz:
    print(f"Sistem tarafından beklenen cevap: {dogru_cevap}")

    # Senin söylediğin (text) ile doğru cevabı karşılaştırıyoruz:
    if text.lower() == dogru_cevap:  # Eğer ikisi birbirine eşitse:
        print("Tebrikler! Doğru telaffuz ettiniz. 🎉") # Ekrana kutlama mesajı yaz
    else:  # Eğer ikisi birbirine eşit değilse (yanlışsa):
        hata_sayisi += 1 # Hata sayısını 1 artır
        print(f"Yanlış! Kalan canınız: {3 - hata_sayisi}") # Kullanıcıya kaç canı kaldığını söyle
        print(f"Maalesef yanlış. Söylediğiniz: {text}, Beklenen: {dogru_cevap}") # Hatayı söyle
    hata_sayisi += 1 # Bunu da hata say ve can düş
    if hata_sayisi >= 3: # Eğer hata sayısı 3 veya daha fazla ise:
        print("Oyun Bitti! 3 kez hata yaptığınız için program sonlandırıldı.")