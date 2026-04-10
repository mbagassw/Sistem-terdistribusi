# 📡 MQTT Publish–Subscribe Monitoring System

Proyek ini merupakan implementasi sistem **publish–subscribe berbasis MQTT** untuk monitoring resource komputer secara real-time, meliputi CPU, Memory, dan Battery. Sistem ini menggunakan **HiveMQ Cloud** sebagai broker dan menampilkan data melalui **dashboard web berbasis Flask**.

---

## 🚀 Fitur Utama

- Implementasi arsitektur Publish–Subscribe (MQTT)
- Menggunakan HiveMQ Cloud Broker
- Multiple Publisher (CPU, Memory, Battery)
- Multiple Subscriber:
  - Subscriber 1 → Monitoring lengkap (CPU, Memory, Battery)
  - Subscriber 2 → Monitoring terbatas (CPU & Memory only)
- Dashboard web real-time menggunakan Flask
- Status ONLINE / OFFLINE berdasarkan timeout
- Filtering topik pada subscriber

---

## 🧠 Arsitektur Sistem

Alur sistem:

Publisher → MQTT Broker → Subscriber Web Dashboard

---

## 📂 Struktur Proyek
- publisher_cpu.py
- publisher_memory.py
- publisher_battery.py
- subscriber1.py
- subscriber2.py
- README.md
- requirements.txt

---

## ⚙️ Teknologi yang Digunakan

- Python
- Flask
- MQTT (paho-mqtt)
- HiveMQ Cloud
- HTML, CSS, JavaScript

---
## 🔥 Pengembangan Selanjutnya

* Pengurangan delay pengiriman data terhadap setiap subscriber
* Penambahan sensor monitoring lainnya

---

## 👨‍💻 Author

* Nama: Muhammad Bagas Satrio W
* Project: Tugas Sistem Terdistribusi

---

## 📜 Lisensi

Project ini dibuat untuk keperluan pembelajaran dan tugas akademik.
