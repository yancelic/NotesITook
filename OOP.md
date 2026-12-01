# Nesneye Yönelik Programlama (OOP) - Polimorfizm ve Constructor Yapıları

---

## 1. Polimorfizm (Çok Biçimlilik) Nedir?

**Polimorfizm (Polymorphism)**, aynı isimdeki bir eylemin/metodun farklı nesneler veya farklı durumlar için farklı şekillerde davranabilme yeteneğidir. 

> [!NOTE] "Kalıtım (Inheritance) yoksa polimorfizm yoktur" İfadesi Doğru mu?
> **Kısmen doğru, kısmen eksik:**
> - **Dinamik (Run-Time) Polimorfizm (Overriding)** için **Kalıtım (Inheritance) ŞARTTIR**. Üst sınıf-alt sınıf ilişkisi olmadan metot ezme (override) yapılamaz.
> - Ancak **Statik (Compile-Time) Polimorfizm (Overloading)** aynı sınıf içinde de gerçekleşir; kalıtım ilişkisi zorunlu değildir.

---

## 2. Compile-Time Polymorphism (Statik Polimorfizm / Early Binding)

Derleme zamanında hangi metodun çağrılacağının belirlendiği polimorfizm türüdür. Derleyici, çağrılan metodun adına ve gönderilen **parametrelerin tipine/sayısına** bakarak hangi metodun çalışacağına derleme aşamasında karar verir (**Erken Bağlama / Early Binding**).

### A. Metot Aşırı Yükleme (Method Overloading)
Aynı sınıf içerisinde aynı isme sahip birden fazla metot tanımlanmasıdır.

> [!WARNING] Sınav Tuzağı: Dönüş Tipi (Return Type) Tek Başına Yetmez!
> Metotların **yalnızca dönüş tiplerini (return type)** değiştirmek overloading için **YETMEZ**!
> Metot isimleri aynı kalırken mutlaka **parametre sayısı**, **parametre veri tipleri** veya **parametre sıralaması** farklı olmalıdır. Yalnızca dönüş tipi farklıysa derleyici hata verir (*"method already defined"*).

#### Derste Bahsedilen `Math.abs()` Örneği
Java'daki standart `Math.abs()` metodu, statik polimorfizmin (overloading) en bilinen örneğidir:
```java
public static int abs(int a);
public static long abs(long a);
public static float abs(float a);
public static double abs(double a);
```
Metot ismi hepsinde `abs`'dir; ancak verdiğiniz argümanın türüne göre (int, double vb.) derleme anında uygun olan metot bağlanır.

---

## 3. Constructor (Yapıcı Metot) Yapıları

Constructor'lar, sınıftan `new` anahtar kelimesiyle yeni bir nesne üretilirken çalışan özel metotlardır.

### Sıkça Karıştırılan Sorular ve Kurallar

> [!IMPORTANT] Soru: "Sınıf / Constructor hiçbir şekilde değer döndürmez mi?"
> **Evet, constructor'lar hiçbir şekilde değer döndürmez!**
> - Constructor'ların bir dönüş tipi (`return type`) **yoktur**; hatta başına `void` bile yazılamaz! (Eğer `void sinif()` yazarsanız, Java onu constructor değil normal bir metot kabul eder).
> - Görevi bir değer döndürmek değil, Heap belleğinde açılan yeni nesnenin niteliklerine başlangıç değerlerini atamak (initialize etmek) ve nesneyi ayağa kaldırmaktır.

### A. Default Constructor (Varsayılan Yapıcı)
- Parametresi ve dönüş tipi olmayan, adı sınıf adıyla birebir aynı olan yapıcı metottur.
- **Neden "Default" denir?** Siz sınıf içine hiçbir constructor yazmazsanız, Java arka planda otomatik olarak parametresiz ve içi boş bir varsayılan constructor oluşturur.

### B. Overloaded Constructor (Aşırı Yüklenmiş / Parametreli Yapıcı)
- Bir sınıfta farklı parametre kombinasyonlarına sahip birden fazla constructor bulunabilir.
- **Ne işe yarar?** Kullanıcıyı bir sınıftan nesne üretirken belirli başlangıç değerlerini girmeye **zorlamak** veya nesneyi farklı şekillerde ilklendirebilmek için kullanılır.

> [!CAUTION] Kritik Kural: Otomatik Default Constructor Ne Zaman Kaybolur?
> Bir sınıfa parametreli bir constructor yazdığınız anda, Java **otomatik varsayılan constructor üretmeyi bırakır**. Artık parametresiz nesne üretmek (`new Ogrenci()`) isterseniz, varsayılan constructor'ı da sınıf içine **açıkça (manuel olarak)** yazmanız gerekir.

### C. `this` Anahtar Kelimesi (`this.a = a;`)
- Parametre olarak gelen değişken ismiyle, sınıfın kendi nitelik (field/attribute) ismi aynı olduğunda isim çakışması (variable shadowing) yaşanır.
- `this.a`, o an üzerinde çalışılan nesnenin kendi alanını ifade eder.
- `this.a = a;` yazıldığında, parametreden gelen değer nesnenin kendi kalıcı bellek alanına aktarılır.

```java
public class Ogrenci {
    int numara;
    String ad;

    // 1. Default (Parametresiz) Constructor
    public Ogrenci() {
        this.numara = 0;
        this.ad = "Belirtilmedi";
    }

    // 2. Overloaded (Tek Parametreli) Constructor
    public Ogrenci(int numara) {
        this.numara = numara;
    }

    // 3. Overloaded (Çok Parametreli) Constructor
    public Ogrenci(int numara, String ad) {
        this.numara = numara; // this ile parametre sınıf değişkenine aktarılır
        this.ad = ad;
    }
}
```

---

## 4. Run-Time Polymorphism (Dinamik Polimorfizm / Late Binding)

Çalışma zamanında (runtime) hangi metodun çalışacağına nesnenin gerçek örneğine bakılarak karar verilen polimorfizm türüdür (**Geç Bağlama / Late Binding**).

### Metot Ezme (Method Overriding)
- **Sadece Kalıtım (Inheritance) İlişkisinde Geçerlidir:** Üst sınıfta (Superclass) tanımlanmış bir metodun, alt sınıfta (Subclass) aynı imza ile gövdesinin yeniden yazılmasıdır.
- **Aynı sınıf içinde override yapılamaz!** Aynı sınıfta yapılan işlem ancak overloading olabilir.
- **Kural:** Metot ismi ve parametre listesi (imzası) üst sınıf ile birebir aynı olmak zorundadır.
- İsteğe bağlı ama önerilen `@Override` notasyonu kullanılır.

```java
class Hayvan {
    void sesCikar() {
        System.out.println("Hayvan ses çıkarıyor.");
    }
}

class Kopek extends Hayvan {
    @Override
    void sesCikar() { // Metot ezme (Overriding)
        System.out.println("Köpek havlıyor: Hav hav!");
    }
}
```

---

## 5. Karşılaştırma: Overloading vs Overriding

Ders slaytında vurgulanan iki polimorfizm türü arasındaki temel farklar:

| Özellik / Kriter | Overloading (Aşırı Yükleme) | Overriding (Metot Ezme) |
| :--- | :--- | :--- |
| **Temel Amaç** | Bir metodun birden fazla ve farklı şekillerde yazılmasını sağlar. | Üst sınıftaki bir metodun alt sınıfa özgü yeni bir metot şeklinde yazılmasını sağlar. |
| **Gerçekleştiği Yer** | **Aynı sınıf** içerisinde gerçekleşir. | **Inheritance (Kalıtım)** ilişkisi olan iki sınıf arasında gerçekleşir. |
| **İsim ve Parametre Kuralı** | Metot isimleri **aynı**, parametreleri **farklı sayıda veya tipte** olmalıdır. | Metot isim ve parametreleri hem üst hem de alt sınıfta **aynı şekilde** tanımlanmış olmalıdır. |
| **Polimorfizm Türü** | **Static Polymorphism** (Compile-Time / Early Binding). | **Dynamic Polymorphism** (Run-Time / Late Binding). |
| **Dönüş Tipi (Return Type)** | Sadece dönüş tipinin farklı olması **yeterli değildir**, parametreler de farklı olmalıdır. | Dönüş değeri primitive ise aynı; non-primitive ise aynı veya alt tiplerinden birisi (**Co-variant**) olmalıdır (Örn: `Number` ve `Integer` gibi). |
| **Constructor Uyumluluğu** | **Constructor Overloading mümkündür.** | **Constructor Overriding imkânsızdır** (Constructor miras alınamaz). |
| **Özel Belirteçler (`private`, `final`, `static`)** | `private`, `final` ve `static` metotlar **overload edilebilir**. | `private`, `final` ve `static` metotlar **override edilemez** (alt sınıfta yeniden tanımlanabilir fakat bu override değil gizlemedir). |
| **Kalıtım (Inheritance) Şartı** | Kalıtım ilişkisi **mevcut değildir** (gerekli değildir). | Kalıtım ilişkisi **mevcuttur (şarttır)**. |

---

## 6. Gerçek Hayatta Nerede ve Neden Kullanırız?

Bu kavramlar sadece teorik bir ders konusu değil, profesyonel yazılım geliştirmede kodun **temiz**, **esnek** ve **sürdürülebilir** olmasını sağlayan temel yapı taşlarıdır:

### 1. Dinamik Polimorfizm (Overriding): E-Ticaret Ödeme Altyapısı
Bir e-ticaret sitesinde müşteriye farklı ödeme seçenekleri sunduğumuzu düşünelim:

```java
// Üst Sınıf (Ortak Şablon)
class OdemeYontemi {
    void ode(double tutar) {
        System.out.println("Ödeme işleniyor...");
    }
}

// Alt Sınıflar (Özelleşmiş Davranışlar)
class KrediKarti extends OdemeYontemi {
    @Override
    void ode(double tutar) {
        System.out.println(tutar + " TL kredi kartından 3D Secure ile çekildi.");
    }
}

class Kripto extends OdemeYontemi {
    @Override
    void ode(double tutar) {
        System.out.println(tutar + " TL karşılığı cüzdandan transfer edildi.");
    }
}
```

> [!TIP] Neden Hayat Kurtarır?
> Sepet onaylandığında `if (yontem == "krediKarti") ... else if (yontem == "kripto") ...` şeklinde onlarca `if-else` yazmak yerine doğrudan tek satırla:
> ```java
> secilenYontem.ode(sepetTutari);
> ```
> çağrısı yapılır. Yarın sisteme `ApplePay` veya `Havale` gibi yeni bir yöntem eklendiğinde ana sepet kodunuza **tek bir satır bile dokunmadan** sadece yeni bir sınıf ekleyerek sistemi büyütebilirsiniz.

---

### 2. Statik Polimorfizm (Overloading): Bildirim / Mesajlaşma Servisi
Bir uygulamada kullanıcılara bildirim atmak istediğinizde:
- `bildirimGonder(String mesaj)` $\rightarrow$ Hızlı sistem içi (Push) bildirim atar.
- `bildirimGonder(String telefon, String mesaj)` $\rightarrow$ SMS gönderir.
- `bildirimGonder(String email, String konu, String mesaj)` $\rightarrow$ E-posta gönderir.

Geliştiricinin onlarca farklı metot ismi ezberlemesine gerek kalmaz; tek bir `bildirimGonder` fonksiyonunu elindeki parametreye göre güvenle çağırır.

---

### 3. Constructor Overloading: Kullanıcı / Profil Kaydı
Bir web sitesine üye olurken:
- **Hızlı Kayıt (Google/Apple ile):** Sadece e-posta ve şifre yeterlidir $\rightarrow$ `new Kullanici("ali@mail.com", "12345");`
- **Tam Profil Kaydı:** E-posta, şifre, telefon ve adres zorunludur $\rightarrow$ `new Kullanici("ali@mail.com", "12345", "0555...", "Kadıköy/İstanbul");`

Böylece kullanıcıyı farklı form senaryolarında nesne üretirken hem esnek bırakır hem de eksik veriyle hatalı nesne oluşmasını engellersiniz.



## Sınıf dizileri

böyle şeyler de varmış.


for ile dizi elemanlarını sayıyorken enhanced for ile bütün elemanları tek tek ekrana yazdırma ödevi verdi


