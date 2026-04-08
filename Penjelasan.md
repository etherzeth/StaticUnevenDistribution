# Static Uneven Distribution

## Inti Program
Program ini mensimulasikan **static uneven distribution** untuk **NRP genap**.

- **Static**: task dibagi di awal dan tidak dipindah lagi.
- **Uneven**: bobot tiap task berbeda-beda.
- Tujuan: membagi task ke beberapa prosesor dan menunjukkan kapan distribusi menjadi **ideal**.

Program ini cocok untuk tugas komputasi paralel yang membahas **pembagian beban secara statis**, karena fokus utamanya adalah bagaimana task didistribusikan ke prosesor agar beban akhir mendekati seimbang.

## Fungsi Penting

### `generate_tasks()`
- Membuat task dengan bobot acak.
- Bobot dibuat berbeda-beda agar distribusi beban tidak merata sejak awal.

### `static_uneven_distribution()`
- Mengurutkan task dari terbesar ke terkecil.
- Membagi task ke prosesor dengan beban paling kecil.
- Ini adalah inti static load balancing.

Tujuan langkah ini adalah supaya task besar tidak menumpuk di satu prosesor saja. Dengan cara ini, beban akhir bisa lebih seimbang.

### `analyze()`
- Menghitung:
- total beban
- ideal load
- makespan
- imbalance ratio
- efficiency
- status ideal / belum ideal

Fungsi ini dipakai untuk menilai apakah hasil pembagian task sudah bagus atau masih terlalu timpang.

### `find_first_ideal()`
- Mencari jumlah task pertama saat distribusi mencapai kondisi ideal.

Bagian ini penting karena tugas meminta program menunjukkan **kapan distribusi ideal tercapai**.

### `main()`
- Menjalankan seluruh program.
- Fungsi ini mengatur urutan proses dari awal sampai akhir.

## Alur Eksekusi
1. Generate task.
2. Urutkan task.
3. Distribusikan task ke prosesor dengan load terkecil.
4. Hitung hasil distribusi.
5. Cek apakah sudah ideal.
6. Cari kapan ideal pertama kali tercapai.

Secara sederhana, program mencoba membuat pembagian beban yang mendekati rata. Jika semua prosesor berada di sekitar nilai ideal, maka distribusi dianggap berhasil.

## Capture Hasil Run
```text
STATIC UNEVEN DISTRIBUTION
NRP genap -> memakai static load balancing

Task awal: [2, 1, 5, 4, 4, 3, 2, 9, 2, 10, 7, 1, 1, 2, 4, 4, 9, 10, 1, 9]

Hasil distribusi statis:
P0: tasks=[10, 5, 4, 2, 1, 1], load=23
P1: tasks=[10, 4, 4, 3, 1, 1], load=23
P2: tasks=[9, 9, 2, 2], load=22
P3: tasks=[9, 7, 4, 2], load=22

Total beban        : 90
Ideal load         : 22.50
Makespan           : 23
Imbalance ratio    : 4.44%
Efficiency         : 97.83%
Batas ideal        : +/- 3.38
Status             : IDEAL

Pencarian kapan distribusi ideal tercapai:
N= 4 | load=[10, 7, 2, 1] | imbalance=180.00% | BELUM
N= 8 | load=[11, 13, 12, 12] | imbalance=16.67% | IDEAL

Distribusi ideal pertama tercapai saat jumlah task = 8
```

## Penjelasan Hasil Compile/Run
- `Task awal` menunjukkan 20 task yang dibangkitkan secara acak, dengan bobot berbeda-beda dari 1 sampai 10.
- Bagian `Hasil distribusi statis` menunjukkan pembagian task ke 4 prosesor. Setiap prosesor menerima kombinasi task yang berbeda, tetapi total bebannya dibuat mendekati sama.
- `P0` dan `P1` memiliki load `23`, sedangkan `P2` dan `P3` memiliki load `22`. Ini berarti selisih antar prosesor hanya `1`, sehingga pembagian bebannya sangat merata.
- `Total beban : 90` artinya seluruh bobot task yang harus dikerjakan oleh semua prosesor berjumlah 90.
- `Ideal load : 22.50` adalah beban rata-rata yang seharusnya diterima tiap prosesor jika pembagian benar-benar seimbang, yaitu `90 / 4`.
- `Makespan : 23` adalah waktu penyelesaian terlama, yaitu load terbesar pada salah satu prosesor. Nilai ini penting karena performa sistem paralel biasanya mengikuti prosesor yang paling lama selesai.
- `Imbalance ratio : 4.44%` menunjukkan tingkat ketimpangan beban. Nilai ini kecil, jadi distribusi beban termasuk baik.
- `Efficiency : 97.83%` menunjukkan efisiensi pembagian beban dibanding kondisi ideal. Karena nilainya mendekati 100%, hasil distribusi dapat dianggap sangat efisien.
- `Batas ideal : +/- 3.38` berarti setiap load prosesor masih dianggap ideal jika tidak berbeda lebih dari 3.38 dari nilai `22.50`.
- `Status : IDEAL` artinya semua load prosesor masih berada dalam rentang ideal tersebut, jadi distribusi utama sudah memenuhi kriteria seimbang.
- Pada bagian `Pencarian kapan distribusi ideal tercapai`, program mencoba jumlah task yang berbeda.
- Saat `N=4`, hasilnya belum ideal karena load `[10, 7, 2, 1]` masih terlalu timpang.
- Saat `N=8`, hasilnya menjadi ideal karena load `[11, 13, 12, 12]` sudah cukup dekat satu sama lain.
- Jadi, kesimpulan dari output tersebut adalah program berhasil melakukan static load balancing dengan baik, dan kondisi ideal pertama kali muncul saat jumlah task mencapai `8`.

## Kesimpulan
- Kode sudah sesuai untuk simulasi **static uneven distribution**.
- Distribusi utama menghasilkan load `23, 23, 22, 22`.
- Distribusi ideal pertama tercapai saat jumlah task = `8`.
- Jadi, program ini sudah memenuhi inti tugas: membagi task secara statis, menggunakan beban yang tidak merata, dan menampilkan kapan kondisi ideal pertama kali dicapai.
