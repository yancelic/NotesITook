# ✍️ Vize İçin Kağıda Kod Yazma Alıştırmaları ve Şablon Rehberi

#vize #kod_yazma #veri_yapilari #oop #sinav_taktigi

> [!IMPORTANT] Sınav Kağıdında Kod Yazma İlkesi
> Hoca bir derleyici (`gcc` / `javac`) değildir! Noktalı virgül veya küçük sözdiziminden korkma. Hoca kağıtta **doğru şablonu, doğru fonksiyon adını ve bellek mantığını** arar. Bu sayfadaki 8 şablonu boş bir kağıda 1-2 kez el yazısıyla kopyaladığında sınavda elin kendiliğinden yazacaktır.

---

## 📌 1. Veri Yapıları ve Uygulamaları (C Dili) — Pazartesi 13:00

### 🚂 Şablon 1: Başa Eleman Ekleme (`ilkdugumekle` / `basaEkle`)
* **Tekerleme:** Üret $\rightarrow$ Doldur $\rightarrow$ Bağla $\rightarrow$ Güncelle
* **Kağıda Yazılacak Kod:**
```c
void basaEkle(int gelen_veri) {
    // 1. Üret (malloc)
    struct dugum* yeni = (struct dugum*)malloc(sizeof(struct dugum));
    
    // 2. Doldur
    yeni->veri = gelen_veri;
    
    // 3. Bağla (eski treni arkasına tak)
    yeni->sonraki = baslangic;
    
    // 4. Güncelle (yeni lokomotif bu oldu)
    baslangic = yeni;
}
```
- [ ] *Kağıda elle 1 kez yazıldı*

---

### 🚂 Şablon 2: Sona Eleman Ekleme (`sonaEkle`)
* **Tekerleme:** Üret $\rightarrow$ Son Vagonu Bul $\rightarrow$ Boş Kancaya Bağla
* **Kağıda Yazılacak Kod:**
```c
void sonaEkle(int gelen_veri) {
    struct dugum* yeni = (struct dugum*)malloc(sizeof(struct dugum));
    yeni->veri = gelen_veri;
    yeni->sonraki = NULL; // Son vagonun arkası boştur

    // Liste tamamen boşsa doğrudan ilk eleman olur
    if (baslangic == NULL) {
        baslangic = yeni;
        return;
    }

    // Son vagonu bulana kadar yürü (son vagonun sonraki == NULL'dır)
    struct dugum* temp = baslangic;
    while (temp->sonraki != NULL) {
        temp = temp->sonraki;
    }

    // Son vagonun kancasını yeni vagona tak
    temp->sonraki = yeni;
}
```
- [ ] *Kağıda elle 1 kez yazıldı*

---

### 🚂 Şablon 3: Listeyi Gezinme (Yazdırma / Sayma / Toplama)
* **Tekerleme:** Baştan Başla $\rightarrow$ NULL Olana Kadar Yürü $\rightarrow$ Zıpla
* **Kağıda Yazılacak Kod:**
```c
int listeToplami() {
    int toplam = 0;
    struct dugum* temp = baslangic;

    while (temp != NULL) {
        toplam += temp->veri;
        temp = temp->sonraki; // Sonraki vagona zıpla
    }

    return toplam;
}
```
- [ ] *Kağıda elle 1 kez yazıldı*

---

### 🚂 Şablon 4: Baştan Eleman Silme (`bastanSil`)
* **Tekerleme:** Başı Yedekle $\rightarrow$ Head'i Kaydır $\rightarrow$ Belleği Temizle (`free`)
* **Kağıda Yazılacak Kod:**
```c
void bastanSil() {
    if (baslangic == NULL) return; // Liste boşsa bir şey yapma

    struct dugum* silinecek = baslangic;
    baslangic = baslangic->sonraki; // Lokomotifi 2. vagona geçir
    free(silinecek);               // Eski vagonu hafızadan sil
}
```
- [ ] *Kağıda elle 1 kez yazıldı*

---

## 📌 2. Nesneye Yönelik Programlama (Java / OOP) — Çarşamba 11:00

### ☕ Şablon 5: Temel Sınıf, Kapsülleme (Encapsulation) & Constructor
* **Kağıda Yazılacak Kod:**
```java
public class Ogrenci {
    // 1. Özellikler (private)
    private String ad;
    private int numara;

    // 2. Yapıcı Metot (Constructor)
    public Ogrenci(String ad, int numara) {
        this.ad = ad;
        this.numara = numara;
    }

    // 3. Getter ve Setter Metotları
    public String getAd() {
        return ad;
    }

    public void setAd(String ad) {
        this.ad = ad;
    }
}
```
- [ ] *Kağıda elle 1 kez yazıldı*

---

### ☕ Şablon 6: Kalıtım (Inheritance), `extends` ve `super()`
* **Kağıda Yazılacak Kod:**
```java
public class Calisan {
    protected String isim;
    protected double maas;

    public Calisan(String isim, double maas) {
        this.isim = isim;
        this.maas = maas;
    }
}

// Alt Sınıf (Subclass)
public class Muhendis extends Calisan {
    private String uzmanlikAlani;

    public Muhendis(String isim, double maas, String uzmanlikAlani) {
        super(isim, maas); // Üst sınıfın yapıcısını çağırır
        this.uzmanlikAlani = uzmanlikAlani;
    }
}
```
- [ ] *Kağıda elle 1 kez yazıldı*

---

### ☕ Şablon 7: Metot Ezme (`@Override`) ve Polimorfizm
* **Kağıda Yazılacak Kod:**
```java
public class Hayvan {
    public void sesCikar() {
        System.out.println("Hayvan ses çıkarıyor");
    }
}

public class Kopek extends Hayvan {
    @Override
    public void sesCikar() {
        System.out.println("Hav hav!");
    }
}
```
- [ ] *Kağıda elle 1 kez yazıldı*

---

### ☕ Şablon 8: `main` İçinde Nesne Üretme (`new`) & Bellek Çağrısı
* **Kağıda Yazılacak Kod:**
```java
public class Main {
    public static void main(String[] args) {
        // Stack'te referans (ogr), Heap'te nesne oluşur
        Ogrenci ogr = new Ogrenci("Ahmet", 101);
        System.out.println(ogr.getAd());
    }
}
```
- [ ] *Kağıda elle 1 kez yazıldı*

---

## 📅 Kağıt Alıştırması Takvimi

* **28 Ekim Çarşamba:** Veri Yapıları Şablon 1, 2, 3 ve 4 (A4 kağıdına 1'er kez tükenmez kalemle yazılacak).
* **29 Ekim Perşembe (Tatil Günü):** Java OOP Şablon 5, 6, 7 ve 8 (A4 kağıdına 1'er kez tükenmez kalemle yazılacak).
* **01 Kasım Pazar:** Sınav öncesi son prova: Şablon 1 (basaEkle) ve Şablon 5 (Ogrenci Sınıfı) bakmadan karalanacak.
