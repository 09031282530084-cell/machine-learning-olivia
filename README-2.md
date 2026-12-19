# From Data to Insight: EDA Brazilian E-Commerce (Olist)

Analisis data end-to-end pada **Brazilian E-Commerce Public Dataset by Olist**: mulai dari data preparation, EDA, visualisasi, hingga dashboard Streamlit. Machine learning (Decision Tree) dipakai sebagai pendukung insight, bukan fokus utama.

## Dataset
[Brazilian E-Commerce Public Dataset by Olist (Kaggle)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). Tabel yang dipakai: `orders`, `order_items`, `order_reviews`, `products`, `customers`, dan `product_category_name_translation`.

## Pertanyaan Analisis
1. Kategori produk apa yang menghasilkan revenue tertinggi?
2. Bagaimana tren pesanan dan revenue per bulan?
3. Apakah keterlambatan pengiriman memengaruhi review pelanggan?
4. Wilayah mana yang pengirimannya paling lama?

## Struktur Repository
```
├── notebook.ipynb        # analisis lengkap (CRISP-DM)
├── app.py                # dashboard Streamlit
├── requirements.txt
├── README.md
└── data/
    ├── raw/              # CSV asli Olist (tidak di-upload ke GitHub, terlalu besar)
    └── olist_clean.csv.gz  # data bersih hasil notebook, dipakai dashboard
```

## Cara Menjalankan
```bash
pip install -r requirements.txt

# 1) Notebook: taruh CSV Olist di data/raw/, lalu jalankan semua sel notebook.ipynb
#    (di Google Colab: unggah CSV ke /content, jalankan semua sel,
#     lalu unduh data/olist_clean.csv.gz ke folder data/ di repo)

# 2) Dashboard
streamlit run app.py
```

## Ringkasan Insight
> Salin hasil dari bagian **"6. Insight dan Kesimpulan"** di notebook setelah dijalankan pada dataset asli.

- Insight 1: ...
- Insight 2: ...
- Insight 3: ...

## Dashboard
- Link dashboard: _(isi setelah deploy di Streamlit Community Cloud)_
- Screenshot: _(opsional)_
