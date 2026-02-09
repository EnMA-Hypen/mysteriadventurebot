import time
import random

class GameKuda:
    def __init__(self):
        self.nama_kuda = ""
        self.horse_love = 30
        self.skenario_dimainkan = []
        self.game_over = False
        self.game_won = False
        self.is_still_in_love = False
    
    def generate_efek_positif(self):
        """Generate random efek positif (1-8)"""
        return random.randint(1, 8)
    
    def generate_efek_negatif(self):
        """Generate random efek negatif (-10 sampai -1)"""
        return random.randint(-10, -1)
    
    def tampilkan_pilihan_acak(self, all_pilihan):
        """Menampilkan 4 pilihan yang dipilih secara acak dari 8 pilihan"""
        pilihan_terpilih = random.sample(all_pilihan, 4)
        for i, opsi in enumerate(pilihan_terpilih, 1):
            print(f"{i}. {opsi['nama']}")
        return pilihan_terpilih
    
    def tampilkan_status(self):
        """Menampilkan status permainan"""
        bar_length = 30
        filled = int((self.horse_love / 100) * bar_length)
        bar = "█" * filled + "░" * (bar_length - filled)
        print(f"\n{'='*50}")
        print(f"Kuda: {self.nama_kuda.upper()}")
        print(f"Horse's Love: [{bar}] {self.horse_love}%")
        print(f"{'='*50}\n")
    
    def tampilkan_transformasi(self):
        """Menampilkan transformasi kuda menjadi manusia dengan ASCII art"""
        if self.is_still_in_love:
            self.tampilkan_still_in_love_ending()
            return
            
        print("\n" + "="*60)
        print("✨ SESUATU YANG AJAIB TERJADI! ✨")
        print("="*60 + "\n")
        
        # Animasi transformasi
        tahap = [
            """
            Cahaya golden mulai bersinar...
            
            ╭─────────────╮
            │    🐴      │
            ╰─────────────╯
            """,
            """
            Cahaya semakin terang!
            
            ╭─────────────╮
            │  💫 🐴 💫  │
            ╰─────────────╯
            """,
            """
            Tubuh kuda mulai berubah...
            
            ╭─────────────╮
            │  ✨ 🌟 ✨  │
            ╰─────────────╯
            """,
            """
            Transformasi sempurna!
            
            ╭─────────────╮
            │  ✨ 👤 ✨  │
            ╰─────────────╯
            """
        ]
        
        for tahap_animasi in tahap:
            print(tahap_animasi)
            time.sleep(1.5)
        
        print(f"\n🌟 Kuda Anda, {self.nama_kuda.upper()}, telah berubah menjadi manusia! 🌟\n")
        time.sleep(2)
    
    def tampilkan_still_in_love_ending(self):
        """Ending khusus untuk nama 'Still In Love' """
        print("\n" + "💖" * 30)
        print("💖" * 30)
        
        ascii_magic = """
        
        💖  💖  💖  💖  💖  💖  💖
        
                ✨ TRANSFORMASI ✨
                    
                💖 🐴 💖  →  💖 👤 💖
        
        💖  💖  💖  💖  💖  💖  💖
        
        """
        print(ascii_magic)
        time.sleep(2)
        
        print("💖" * 30)
        print("""
        ╔════════════════════════════════════════════╗
        ║                                            ║
        ║  💖 ENDING ISTIMEWA: TAKDIR YANG TERTULIS 💖  ║
        ║                                            ║
        ║  Saat ikatan cinta mencapai puncaknya,    ║
        ║  keajaiban terjadi!                       ║
        ║                                            ║
        ║  {NAMA} berubah menjadi manusia dengan     ║
        ║  cinta murni yang bersinar dari mata.     ║
        ║                                            ║
        ║  Tanpa kata-kata, Anda berdua pergi       ║
        ║  bersama menuju cakrawala baru,           ║
        ║  meninggalkan dunia duniawi...            ║
        ║                                            ║
        ║  💖 💖 💖 PERJALANAN CINTA JIWA 💖 💖 💖    ║
        ║                                            ║
        ║  Kalian berdua hilang di angin malam,    ║
        ║  bersatu dalam dimensi lain yang penuh   ║
        ║  cinta dan keajaiban abadi...             ║
        ║                                            ║
        ╚════════════════════════════════════════════╝
        """.format(NAMA=self.nama_kuda.upper()))
        print("💖" * 30)
        print("💖" * 30)
        time.sleep(3)
    
    def tampilkan_ending_bersama(self):
        """Ending ketika memilih untuk bersama"""
        print("\n" + "="*60)
        print("💕 ENDING: HIDUP BERSAMA 💕")
        print("="*60 + "\n")
        
        ascii_ending_bersama = """
        
                    👨‍🤝‍👨
                      ||
                  __||__||__
                 (__)    (__)
                
        Hari demi hari terlewat dengan penuh sukacita.
        
        ╔════════════════════════════════════════════╗
        ║  Anda dan {NAMA} memutuskan untuk tetap    ║
        ║  bersama untuk selamanya. Dari seorang     ║
        ║  teman setia, {NAMA} menjadi orang yang    ║
        ║  paling Anda cintai.                       ║
        ║                                            ║
        ║  Ikatan yang telah Anda bangun melalui     ║
        ║  kebaikan dan kasih sayang telah           ║
        ║  menghasilkan keajaiban yang indah.        ║
        ║                                            ║
        ║  ★ ENDING: KEBAHAGIAAN SEJATI ★           ║
        ╚════════════════════════════════════════════╝
        
        """.format(NAMA=self.nama_kuda.upper())
        
        print(ascii_ending_bersama)
        time.sleep(3)
    
    def tampilkan_ending_pergi(self):
        """Ending ketika memilih untuk pergi"""
        print("\n" + "="*60)
        print("🌅 ENDING: KEPERGIAN 🌅")
        print("="*60 + "\n")
        
        ascii_ending_pergi = """
        
                    👤  ....  🚶‍♂️
                    
                    Menghilang di cakrawala
        
        ╔════════════════════════════════════════════╗
        ║  {NAMA} berterima kasih atas semua yang    ║
        ║  telah Anda lakukan. Namun, {NAMA}         ║
        ║  memutuskan untuk melanjutkan hidup        ║
        ║  dengan cara mereka sendiri.               ║
        ║                                            ║
        ║  Dengan senyuman hangat, {NAMA}            ║
        ║  meninggalkan Anda untuk mengarungi        ║
        ║  dunia dan menemukan takdir mereka.        ║
        ║                                            ║
        ║  ★ ENDING: PERPISAHAN YANG INDAH ★        ║
        ║                                            ║
        ║  Meski terpisah, kenangan indah bersama    ║
        ║  akan selamanya tersimpan di hati Anda.    ║
        ╚════════════════════════════════════════════╝
        
        """.format(NAMA=self.nama_kuda.upper())
        
        print(ascii_ending_pergi)
        time.sleep(3)
    
    def pilih_ending(self):
        """User memilih ending mana yang diinginkan"""
        print("\n" + "="*60)
        print("⚖️  PILIHAN TERAKHIR ANDA")
        print("="*60)
        print(f"\n{self.nama_kuda.upper()} menatap Anda dengan mata yang penuh arti.\n")
        print("Apa yang ingin Anda lakukan?\n")
        
        pilihan_ending = [
            {
                "nama": "Mengajak {NAMA} untuk hidup bersama selamanya".format(NAMA=self.nama_kuda.upper()),
                "fungsi": self.tampilkan_ending_bersama
            },
            {
                "nama": "Membiarkan {NAMA} pergi untuk mengejar impian mereka".format(NAMA=self.nama_kuda.upper()),
                "fungsi": self.tampilkan_ending_pergi
            }
        ]
        
        for i, opsi in enumerate(pilihan_ending, 1):
            print(f"{i}. {opsi['nama']}")
        
        while True:
            try:
                time.sleep(0.5)
                pilihan_user = int(input("\nPilihan Anda (1-2): "))
                time.sleep(0.5)
                if 1 <= pilihan_user <= len(pilihan_ending):
                    pilihan_ending[pilihan_user - 1]['fungsi']()
                    return
                else:
                    print("Pilihan tidak valid! Coba lagi.")
                    time.sleep(0.5)
            except ValueError:
                print("Masukkan angka yang valid!")
                time.sleep(0.5)
    
    def cek_kondisi_permainan(self):
        """Mengecek kondisi kemenangan atau kekalahan"""
        if self.horse_love <= 0:
            self.game_over = True
            print("\n╔═════════════════════════════════════════╗")
            print("║    🐴 PERMAINAN GAGAL! 🐴               ║")
            print("║  Kuda Anda pergi karena kehilangan      ║")
            print("║  kepercayaan kepada Anda!               ║")
            print("╚═════════════════════════════════════════╝\n")
            return False
        elif self.horse_love >= 100:
            self.game_won = True
            self.tampilkan_transformasi()
            self.pilih_ending()
            return True
        return None
    
    def skenario_kuda_lapar(self):
        """Skenario: Kuda sedang lapar"""
        print("🐴 KUDA SEDANG LAPAR")
        print(f"─" * 50)
        print(f"{self.nama_kuda} terlihat sangat lapar. Perutnya berbunyi keras.")
        print("Anda harus memberikan makanan yang tepat!\n")
        
        all_pilihan = [
            {
                "nama": "Memberikan rumput berkualitas tinggi (hay premium)",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda sangat menyukai makanan berkualitas ini!"
            },
            {
                "nama": "Memberikan singkong rebus",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Makanan ini cukup membuat kuda puas."
            },
            {
                "nama": "Memberikan jagung mentah",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda makan tapi tidak terlalu antusias."
            },
            {
                "nama": "Memberikan wortel segar",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda sangat menyukai wortel! Dia sangat senang."
            },
            {
                "nama": "Membiarkan kuda mencari makan sendiri",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda marah karena Anda mengabaikannya!"
            },
            {
                "nama": "Memberikan makanan busuk",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda menolak dan merasa direndahkan!"
            },
            {
                "nama": "Lupa memberi makan kuda",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda sangat kelaparan dan kecewa pada Anda!"
            },
            {
                "nama": "Memberikan makanan terlalu banyak",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda sakit perut dan marah pada Anda!"
            }
        ]
        
        pilihan = self.tampilkan_pilihan_acak(all_pilihan)
        return self.tampilkan_pilihan(pilihan)
    
    def skenario_kuda_sakit(self):
        """Skenario: Kuda sedang sakit"""
        print("🐴 KUDA SEDANG SAKIT")
        print(f"─" * 50)
        print(f"{self.nama_kuda} terlihat tidak sehat. Dia bersin-bersin.")
        print("Anda harus merawatnya dengan baik!\n")
        
        all_pilihan = [
            {
                "nama": "Memanggil dokter hewan profesional",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Dokter hewan memberikan perawatan terbaik. Kuda cepat pulih dan sangat berterima kasih!"
            },
            {
                "nama": "Memberikan obat herbal tradisional",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Obat herbal membantu, meski agak lambat."
            },
            {
                "nama": "Memberikan air hangat dan istirahat",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Perawatan sederhana, namun cukup efektif."
            },
            {
                "nama": "Memberikan makanan bergizi khusus penyakit",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda mulai pulih perlahan dengan nutrisi yang tepat."
            },
            {
                "nama": "Membiarkan kuda sembuh sendiri",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kondisi kuda malah semakin memburuk. Dia sangat marah pada Anda!"
            },
            {
                "nama": "Memberikan obat sembarangan",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Obat membuat kondisi kuda semakin parah!"
            },
            {
                "nama": "Mengabaikan tanda-tanda sakit",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa tidak dipedulikan dan kesehatan memburuk!"
            },
            {
                "nama": "Menyuruh kuda bekerja dalam kondisi sakit",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda sangat lemah dan jatuh! Kepercayaan hilang!"
            }
        ]
        
        pilihan = self.tampilkan_pilihan_acak(all_pilihan)
        return self.tampilkan_pilihan(pilihan)
    
    def skenario_kuda_bosan(self):
        """Skenario: Kuda sedang bosan"""
        print("🐴 KUDA SEDANG BOSAN")
        print(f"─" * 50)
        print(f"{self.nama_kuda} terlihat sedang mengantuk dan kurang bersemangat.")
        print("Dia membutuhkan hiburan dan perhatian!\n")
        
        all_pilihan = [
            {
                "nama": "Bermain dengan kuda menggunakan mainan interaktif",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda sangat senang bermain! Dia bersenang-senang dengan Anda."
            },
            {
                "nama": "Menemani kuda berjalan di sekitar kandang",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Aktivitas sederhana membuat kuda lebih ceria."
            },
            {
                "nama": "Memberikan permen/treats khusus kuda",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda menyukai giginya dimanjakan dengan treats."
            },
            {
                "nama": "Mengajak kuda mendengarkan musik lembut",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Musik menenangkan membuat kuda sangat nyaman dan bahagia."
            },
            {
                "nama": "Membiarkan kuda membosankan sendirian",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda semakin bosan dan kehilangan minat pada Anda."
            },
            {
                "nama": "Menyuruh kuda bekerja keras saat sedang bosan",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda semakin frustrasi dan kesal pada Anda!"
            },
            {
                "nama": "Mengurung kuda di kandang tanpa jendela",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa dipenjara dan sangat depresi!"
            },
            {
                "nama": "Menolak perhatian kuda yang mencari kebersamaan",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa ditolak dan kehilangan semangat!"
            }
        ]
        
        pilihan = self.tampilkan_pilihan_acak(all_pilihan)
        return self.tampilkan_pilihan(pilihan)
    
    def skenario_kuda_ingin_dijual(self):
        """Skenario: Ada pembeli yang ingin membeli kuda Anda"""
        print("🐴 ADA PEMBELI YANG MENGGODA")
        print(f"─" * 50)
        print(f"Seorang pedagang datang dengan penawaran menarik untuk membeli {self.nama_kuda}.")
        print("Anda harus menunjukkan kepada kuda bahwa Anda sangat menyayanginya!\n")
        
        all_pilihan = [
            {
                "nama": "Menolak mentah-mentah dan merangkul kuda dengan kasih sayang",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa aman dan dihargai. Ikatan Anda semakin kuat!"
            },
            {
                "nama": "Menolak tapi dengan alasan bisnis, lalu memberikan perhatian ekstra",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa dihargai oleh Anda."
            },
            {
                "nama": "Mengusir pembeli dengan marah",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda tahu Anda akan melindunginya dengan satu nyali!"
            },
            {
                "nama": "Berbisik pada kuda bahwa tidak ada yang bisa memisahkan kalian",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa dicintai dan dimuliakan."
            },
            {
                "nama": "Menerima penawaran dan menjual kuda",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda sangat terluka! Dia merasa dikhianati oleh Anda!"
            },
            {
                "nama": "Bernegosiasi harga dengan pembeli di depan kuda",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa tidak bernilai dan sangat marah!"
            },
            {
                "nama": "Ragu-ragu dan akhirnya menerima penawaran",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda tahu Anda ragu dan merasa sakit hati!"
            },
            {
                "nama": "Meninggalkan kuda bersama pembeli tanpa penjelasan",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa ditinggalkan dan sangat putus asa!"
            }
        ]
        
        pilihan = self.tampilkan_pilihan_acak(all_pilihan)
        return self.tampilkan_pilihan(pilihan)
    
    def skenario_kuda_jalan_jalan(self):
        """Skenario: Kuda ingin jalan-jalan"""
        print("🐴 KUDA INGIN JALAN-JALAN")
        print(f"─" * 50)
        print(f"{self.nama_kuda} terlihat sangat ingin keluar dari kandang.")
        print("Dia menginginkan petualangan dan udara segar!\n")
        
        all_pilihan = [
            {
                "nama": "Membawa kuda berjalan keliling desa yang indah",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda sangat senang melihat pemandangan baru. Bonding time yang bermakna!"
            },
            {
                "nama": "Mengajak kuda ke padang rumput hijau",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda menikmati rumput segar dan suasana terbuka."
            },
            {
                "nama": "Membawa kuda ke sungai untuk minum",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda sangat senang bermain air dan terasa segar!"
            },
            {
                "nama": "Mengajak kuda berlari santai di taman",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda menikmati olahraga dan kebersamaan dengan Anda!"
            },
            {
                "nama": "Membiarkan kuda keluar sebentar, lalu cepat kembali",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda kurang puas karena waktu terlalu singkat."
            },
            {
                "nama": "Menolak dan membiarkan kuda tetap di kandang",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda semakin frustrasi dan marah pada Anda!"
            },
            {
                "nama": "Membawa kuda ke tempat yang berbahaya",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa tidak aman dan curiga pada Anda!"
            },
            {
                "nama": "Membawa kuda jalan tapi membiarkannya sendirian",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa diabaikan dan sepi!"
            }
        ]
        
        pilihan = self.tampilkan_pilihan_acak(all_pilihan)
        return self.tampilkan_pilihan(pilihan)
    
    def skenario_kuda_kotor(self):
        """Skenario: Kuda sedang kotor dan membutuhkan mandi"""
        print("🐴 KUDA MEMBUTUHKAN MANDI")
        print(f"─" * 50)
        print(f"{self.nama_kuda} penuh dengan lumpur dan debu. Dia sangat kotor!")
        print("Saatnya memberikan perawatan grooming yang baik!\n")
        
        all_pilihan = [
            {
                "nama": "Memandikan kuda dengan air hangat dan sampo khusus",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa segar dan cantik! Dia sangat senang dan berterima kasih!"
            },
            {
                "nama": "Menggunakan air es untuk mandi yang menyegarkan",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa segar dan penuh energi setelah mandi!"
            },
            {
                "nama": "Membersihkan kuda dengan sikat dan kain basah",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda terasa lebih baik meskipun tidak sepenuhnya bersih."
            },
            {
                "nama": "Memberikan pijat sambil membersihkan",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa dipanjakan dan sangat nyaman! Bonding moments!"
            },
            {
                "nama": "Membiarkan kuda tetap kotor",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa diabaikan dan tidak dirawat dengan baik!"
            },
            {
                "nama": "Memandikan dengan air yang terlalu panas",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda terluka dan merasa tidak aman dengan Anda!"
            },
            {
                "nama": "Menggunakan bahan kimia berbahaya untuk membersihkan",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda sakit dan marah karena Anda tidak berhati-hati!"
            },
            {
                "nama": "Memaksa mandi saat kuda tidak mau",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa dipaksa dan merasa tidak dihormati!"
            }
        ]
        
        pilihan = self.tampilkan_pilihan_acak(all_pilihan)
        return self.tampilkan_pilihan(pilihan)
    
    def skenario_kuda_takut_badai(self):
        """Skenario: Kuda sedang takut badai"""
        print("🐴 BADAI DATANG - KUDA KETAKUTAN")
        print(f"─" * 50)
        print(f"{self.nama_kuda} sangat ketakutan mendengar suara badai!")
        print("Anda harus memberikan kenyamanan dan keamanan!\n")
        
        all_pilihan = [
            {
                "nama": "Merangkul kuda dengan lembut dan menenangkan",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa aman di pelukan Anda dan ketakutannya hilang!"
            },
            {
                "nama": "Membawa kuda ke tempat berlindung yang aman dan nyaman",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa dilindungi dan tenang."
            },
            {
                "nama": "Berbicara lembut dan dengan tenang pada kuda",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Suara Anda yang menenangkan membuat kuda merasa lebih tenang."
            },
            {
                "nama": "Memberikan treats sambil menenangkan kuda",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda terdistraksi dan merasa diperhatikan saat takut."
            },
            {
                "nama": "Mengabaikan kuda yang ketakutan",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa sangat sendirian dan ketakutan meningkat!"
            },
            {
                "nama": "Meneriaki kuda untuk \"berhenti berteriak\"",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda semakin panik dan tidak percaya pada Anda!"
            },
            {
                "nama": "Meninggalkan kuda di tempat terbuka saat badai",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda mengalami trauma dan marah besar pada Anda!"
            },
            {
                "nama": "Membuat kuda bekerja meskipun ketakutan",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa dikhianati saat paling membutuhkan Anda!"
            }
        ]
        
        pilihan = self.tampilkan_pilihan_acak(all_pilihan)
        return self.tampilkan_pilihan(pilihan)
    
    def skenario_kuda_bertemu_hewan_liar(self):
        """Skenario: Kuda bertemu dengan hewan liar"""
        print("🐴 PERTEMUAN DENGAN HEWAN LIAR")
        print(f"─" * 50)
        print(f"{self.nama_kuda} tiba-tiba bertemu dengan hewan liar di dekat kandang!")
        print("Anda harus melindunginya dengan cepat!\n")
        
        all_pilihan = [
            {
                "nama": "Berlari cepat dan melindungi kuda dari ancaman",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa dicintai dan dilindungi. Ikatan semakin kuat!"
            },
            {
                "nama": "Mengalihkan perhatian hewan liar sambil membawa kuda ke aman",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda menyadari Anda bersedia mengorbankan diri untuk mereka!"
            },
            {
                "nama": "Memanggil bantuan sambil menenangkan kuda",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa Anda bertanggung jawab dan peduli."
            },
            {
                "nama": "Menggunakan suara keras untuk mengusir hewan liar",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda terselamatkan dan berterima kasih pada Anda!"
            },
            {
                "nama": "Membiarkan kuda menghadapi sendiri",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda terluka dan sangat marah karena Anda tidak membantu!"
            },
            {
                "nama": "Lari dan meninggalkan kuda sendirian",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda terluka dan merasa dikhianati oleh Anda!"
            },
            {
                "nama": "Hanya berdiri dan melihat tanpa berbuat apa-apa",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda kecewa dan merasa tidak dilindungi!"
            },
            {
                "nama": "Menggunakan kekerasan berlebihan pada hewan liar",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda takut pada Anda dan mencurigai tindakan kekerasan Anda!"
            }
        ]
        
        pilihan = self.tampilkan_pilihan_acak(all_pilihan)
        return self.tampilkan_pilihan(pilihan)
    
    def skenario_kuda_grooming(self):
        """Skenario: Kuda sedang ingin dirawat (grooming)"""
        print("🐴 WAKTU PERAWATAN KHUSUS")
        print(f"─" * 50)
        print(f"{self.nama_kuda} menunjukkan tanda-tanda ingin dirawat dengan khusus!")
        print("Anda bisa memberikan perawatan kecantikan dan grooming!\n")
        
        all_pilihan = [
            {
                "nama": "Menyisir rambut kuda dengan lembut dan teliti",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda sangat senang diperlakukan dengan lembut! Bonding time istimewa!"
            },
            {
                "nama": "Memotong kuku dan memberikan pijat kaki",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa segar dan dirawat dengan profesional!"
            },
            {
                "nama": "Membersihkan telinga dan mata kuda",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa lebih sehat dan dihargai!"
            },
            {
                "nama": "Memberikan spa lengkap dengan massage aromaterapi",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa dijadikan ratu/raja! Kepercayaan meningkat drastis!"
            },
            {
                "nama": "Mengabaikan permintaan grooming kuda",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa tidak dirawat dan diabaikan!"
            },
            {
                "nama": "Menyisir dengan kasar dan menyakitkan",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda terluka dan takut pada Anda!"
            },
            {
                "nama": "Menggunakan alat grooming yang tidak steril",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda sakit dan merasa tidak dirawat dengan baik!"
            },
            {
                "nama": "Grooming sambil sedang marah pada kuda",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasakan energi negatif Anda dan menjadi takut dan marah!"
            }
        ]
        
        pilihan = self.tampilkan_pilihan_acak(all_pilihan)
        return self.tampilkan_pilihan(pilihan)
    
    def skenario_kuda_kenang_kenangan(self):
        """Skenario: Kuda ingin berbagi momen kenang-kenangan dengan Anda"""
        print("🐴 MOMEN SPESIAL BERSAMA")
        print(f"─" * 50)
        print(f"{self.nama_kuda} mengajak Anda untuk berbagi momen spesial dan memorable!")
        print("Ini adalah kesempatan untuk menciptakan kenang-kenangan indah!\n")
        
        all_pilihan = [
            {
                "nama": "Menghabiskan seharian penuh bersama kuda dengan berbagai aktivitas",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa Anda menghargai setiap detik bersama mereka! Hati semakin dekat!"
            },
            {
                "nama": "Mengambil foto bersama kuda di tempat yang indah",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda senang diabadikan bersama Anda! Momen yang tak terlupakan!"
            },
            {
                "nama": "Membuat jurnal tentang perjalanan bersama kuda",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda merasa hidup Anda terikat dengan mereka selamanya!"
            },
            {
                "nama": "Membangun dedikasi monumen atau tanda spesial untuk kenang-kenangan",
                "efek": self.generate_efek_positif(),
                "deskripsi": "Kuda tahu Anda akan mengingat mereka selamanya! Ikatan abadi terbentuk!"
            },
            {
                "nama": "Menolak untuk membuat kenang-kenangan",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa Anda tidak ingin diingat dengannya!"
            },
            {
                "nama": "Bermain dengan kuda tapi tanpa sungguh-sungguh",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasakan Anda tidak hadir sepenuhnya!"
            },
            {
                "nama": "Memaksakan aktivitas yang tidak disukai kuda",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa dipaksa dan tidak dihormati!"
            },
            {
                "nama": "Sibuk dengan hal lain saat kuda ingin quality time",
                "efek": self.generate_efek_negatif(),
                "deskripsi": "Kuda merasa tidak penting dibanding aktivitas lain Anda!"
            }
        ]
        
        pilihan = self.tampilkan_pilihan_acak(all_pilihan)
        return self.tampilkan_pilihan(pilihan)
    
    def tampilkan_pilihan(self, pilihan):
        """Menampilkan pilihan dan memproses respons user"""
        while True:
            try:
                time.sleep(0.5)
                pilihan_user = int(input("\nPilihan Anda (1-4): "))
                time.sleep(0.5)
                if 1 <= pilihan_user <= len(pilihan):
                    pilihan_terpilih = pilihan[pilihan_user - 1]
                    efek = pilihan_terpilih['efek']
                    deskripsi = pilihan_terpilih['deskripsi']
                    
                    # Update horse love
                    self.horse_love += efek
                    self.horse_love = max(0, min(100, self.horse_love))  # Batasi 0-100
                    
                    print(f"\n✨ {deskripsi}")
                    time.sleep(0.5)
                    if efek > 0:
                        print(f"⬆️  Horse's Love: +{efek}%")
                    else:
                        print(f"⬇️  Horse's Love: {efek}%")
                    time.sleep(0.5)
                    time.sleep(1.5)
                    return True
                else:
                    print("Pilihan tidak valid! Coba lagi.")
                    time.sleep(0.5)
            except ValueError:
                print("Masukkan angka yang valid!")
                time.sleep(0.5)
    
    def pilih_skenario_acak(self):
        """Memilih skenario secara acak"""
        skenario_list = [
            self.skenario_kuda_lapar,
            self.skenario_kuda_sakit,
            self.skenario_kuda_bosan,
            self.skenario_kuda_ingin_dijual,
            self.skenario_kuda_jalan_jalan,
            self.skenario_kuda_kotor,
            self.skenario_kuda_takut_badai,
            self.skenario_kuda_bertemu_hewan_liar,
            self.skenario_kuda_grooming,
            self.skenario_kuda_kenang_kenangan
        ]
        
        skenario = random.choice(skenario_list)
        skenario()
    
    def mainkan(self):
        """Fungsi utama permainan"""
        print("\n" + "="*50)
        print("    🐴 PETUALANGAN DI KANDANG KUDA 🐴")
        print("="*50 + "\n")
        
        # Input nama kuda
        self.nama_kuda = input("Berikan nama untuk kuda Anda: ").strip()
        if not self.nama_kuda:
            self.nama_kuda = "Kuda"
        
        # Cek apakah nama adalah "Still In Love" (case-insensitive)
        if self.nama_kuda.lower() == "still in love":
            self.is_still_in_love = True
            self.tampilkan_transformasi()
            return
        
        print(f"\n✨ Selamat datang! Kuda Anda bernama: {self.nama_kuda.upper()}")
        print(f"Kepercayaan awal kuda terhadap Anda adalah 30%")
        print("Tujuan Anda: Tingkatkan kepercayaan kuda hingga 100%!")
        print("⚠️  Hati-hati! Jika kepercayaan turun ke 0%, permainan gagal!\n")
        
        time.sleep(2)
        
        # Loop permainan
        rondan = 1
        while not self.game_over and not self.game_won:
            print(f"\n{'='*50}")
            print(f"RONDE {rondan}")
            print(f"{'='*50}")
            
            self.tampilkan_status()
            
            # Jalankan skenario acak
            self.pilih_skenario_acak()
            
            # Cek kondisi
            kondisi = self.cek_kondisi_permainan()
            if kondisi is not None:
                break
            
            time.sleep(1)
            rondan += 1
        
        self.tampilkan_status()

def game_utama():
    while True:
        game = GameKuda()
        game.mainkan()
        
        # Tanya mainkan lagi
        time.sleep(0.5)
        print("Ingin bermain lagi? (ya/tidak): ", end="")
        time.sleep(0.5)
        jawab = input().lower()
        time.sleep(0.5)
        if jawab not in ['ya', 'y']:
            print("\n👋 Terima kasih sudah bermain! Sampai jumpa lagi!\n")
            break

if __name__ == "__main__":
    game_utama()