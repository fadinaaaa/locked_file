#!/usr/bin/env python
# coding: utf-8

# In[1]:


get_ipython().system('pip install PyPDF2')


# In[3]:


from PyPDF2 import PdfWriter, PdfReader

# Fungsi utama untuk mengenkripsi PDF
def encrypt_pdf(input_path, output_path, password):
    # Buat objek PdfWriter
    out = PdfWriter()
    
    # Buka file PDF asli
    file = PdfReader(input_path)
    
    # Identifikasi total halaman file
    num = len(file.pages)
    
    # Program membaca setiap halaman file sesuai halaman yang diidentifikasi
    for idx in range(num):
        page = file.pages[idx]
        out.add_page(page)
    
    # Masukkan password enkripsi
    out.encrypt(password)
    
    # Buka file enkripsi "output_path"
    with open(output_path, "wb") as f:
        # Simpan PDF
        out.write(f)

# Contoh penggunaan fungsi
input_pdf_path = r"D:\D3 Teknik Informatika\Serkom & KMM\Project 1\testing.pdf"
output_pdf_path = r"D:\D3 Teknik Informatika\Serkom & KMM\Project 1\testingWithPW.pdf"
pdf_password = "test123"

# Jalankan fungsi
encrypt_pdf(input_pdf_path, output_pdf_path, pdf_password)
print("PDF berhasil dienkripsi!")


# In[ ]:




