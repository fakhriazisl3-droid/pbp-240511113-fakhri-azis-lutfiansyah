# LKP 4B — Integrasi REST API Express dengan MongoDB Atlas

API CRUD menggunakan Express.js dan Mongoose (MongoDB Atlas).

## Setup & Cara Menjalankan

1. Buat cluster gratis (M0) di [MongoDB Atlas](https://www.mongodb.com/cloud/atlas), buat database user, dan whitelist IP (`0.0.0.0/0` untuk development).
2. Isi file `.env` (file ini diabaikan oleh `.gitignore` agar kredensial tidak ikut ter-commit):
   ```env
   MONGODB_URI=mongodb+srv://<user>:<pass>@cluster.mongodb.net/pbp_db
   PORT=3000
   ```
3. Install dependencies & jalankan server:
   ```bash
   cd lpk-4b
   npm install
   npm run dev   # atau: npm start
   ```

Server berjalan di `http://localhost:3000`.

## Dokumentasi Endpoint

| Method | Endpoint | Deskripsi | Status Code |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/items` | Mengambil semua item (urut terbaru) | `200`, `500` |
| `GET` | `/api/items/:id` | Mengambil 1 item berdasarkan `_id` | `200`, `404`, `400` |
| `POST` | `/api/items` | Menambah item baru (`nama`, `harga`, opsional `kategori`) | `201`, `400` |
| `PUT` | `/api/items/:id` | Memperbarui item berdasarkan `_id` | `200`, `404`, `400` |
| `DELETE` | `/api/items/:id` | Menghapus item berdasarkan `_id` | `200`, `404`, `400` |

### Contoh Body (`POST` / `PUT`)
```json
{
  "nama": "Laptop",
  "harga": 8000000,
  "kategori": "elektronik"
}
```
