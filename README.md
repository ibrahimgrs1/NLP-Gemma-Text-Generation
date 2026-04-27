# Gemma-2 ile Metin Üretimi ve NLP Laboratuvarı

Bu proje, Google'ın **Gemma-2-2b-it** modelini kullanarak Doğal Dil İşleme (NLP) dünyasına giriş niteliğinde bir çalışmadır. Hugging Face ekosistemi üzerinden modern bir dil modelinin nasıl yapılandırılacağını ve çalıştırılacağını içerir.

## 🚀 Proje Hakkında
Bu çalışmada, önceden eğitilmiş bir modelin metin tamamlama ve strateji üretme (TFT örnekleri gibi) yetenekleri test edilmiştir. Projenin temel amaçları:
- `transformers` kütüphanesi ile model ve tokenizer yönetimi.
- GPU ve bellek optimizasyonu (float16 kullanımı).
- Prompt Engineering (İstem Mühendisliği) teknikleri.

## 💡 Kritik Bir Gözlem: Bağlam (Context) Problemi
Projenin geliştirme aşamasında, "Transformers" anahtar kelimesi model tarafından başlangıçta **elektrik trafoları** olarak yorumlanmıştır. Bu durum, LLM'lerin (Büyük Dil Modelleri) anlamsal belirsizlikleri çözmesi için doğru "Prompt" yazımının ve bağlam sunmanın ne kadar kritik olduğunu göstermiştir.

## 🛠️ Kurulum ve Kullanım
1. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install -r requirements.txt

   Hugging Face üzerinden Gemma-2-2b-it erişim izni alın.

gemma_transformer.py dosyasındaki token kısmına kendi token'ınızı ekleyerek çalıştırın.

🛠️ Kullanılan Teknolojiler
Python

PyTorch

Hugging Face Transformers

Gemma-2-2b-it Model

Bu proje bir öğrenme ve portfolyo çalışmasıdır.
