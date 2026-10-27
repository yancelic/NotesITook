# Vize Sınav Taktikleri ve Püf Noktalar

Bu doküman, sınavlarda işlem süresini kısaltan, tuzaklara düşmeyi engelleyen ve puan kaybettirmeyen pratik yöntemleri özetler.

---

## 1. Sayısal Yöntemler Sınav Taktikleri

### A. Casio `Ans` Tuşu ile Sabit Nokta İterasyonu Zinciri
* Fonksiyonu her adımda tekrar tekrar yazmak yerine:
  1. Başlangıç değerini ($x_0$) yazıp **`=`** tuşuna bas (böylece `Ans = x0` olur).
  2. İterasyon formülünde $x$ yerine **`Ans`** tuşunu koy (örn: `SHIFT + √` içine `2*Ans + 5`).
  3. Ardından yalnızca her seferinde **`=`** tuşuna basarak $x_1, x_2, x_3, \dots$ değerlerini anında kağıda geçir.
* **Açı / Mod Tuzağı:** Trigonometrik fonksiyon ($sin, cos, tan$) varsa, hesap makinesinin kesinlikle **RADYAN (RAD)** modunda olduğunu kontrol et. Derece (DEG) modunda kalırsa tüm soru sıfır puan getirir!

### B. Scarborough Durma Kriteri ($n$ Anlamlı Basamak)
$$\epsilon_s = (0.5 \times 10^{2-n})\%$$
* Örnek: $n=3$ için $\epsilon_s = 0.5 \times 10^{-1} = \%0.05$.
* İterasyon bağıl hatası $\epsilon_a = \left|\frac{x_{yeni}-x_{eski}}{x_{yeni}}\right| \times 100\%$ değeri $\epsilon_s$'ten küçük olduğu anda iterasyonu durdur.

---

## 2. Mantık Devreleri Sınav Taktikleri

### A. 2'ye Tümleyen Almanın 2 Saniyelik Hilesi
* Formülle ($1$'e tümleyip $1$ eklemek) uğraşmak yerine:
  - Sayının **en sağından (LSB)** başlayarak sola doğru oku.
  - İlk $1$ rakamını görene kadar olan tüm sıfırları ve ilk $1$'in kendisini **aynen yaz**.
  - O $1$'den sonraki (solundaki) tüm bitleri **tersle** ($0 \to 1$, $1 \to 0$).
  - Örnek: `00110100` $\to$ Sağdan `100` aynen kalır, solundaki `00110` terslenir $\to$ `11001100`.

### B. Çıkarma İşleminde Elde (Carry) Kuralı
$$A - B = A + (-B)$$
* Toplama sonucunda en soldan elde (carry bit) çıkarsa:
  - Elde **ihmal edilir**.
  - Sonuç **POZİTİFTİR**. Doğrudan bulunan değer cevaptır.
* Elde (carry bit) çıkmazsa:
  - Sonuç **NEGATİFTİR**.
  - Gerçek değerin mutlak değerini bulmak için sonucun **tekrar 2'ye tümleyeni** alınır ve önüne eksi ($-$) konur.

---

## 3. İstatistik ve Olasılık Sınav Taktikleri

### A. Altın Sıralama ve Eşitlik
Pozitif veriler için daima:
$$H \le G \le \bar{X}$$
*(Harmonik Ortalama $\le$ Geometrik Ortalama $\le$ Aritmetik Ortalama)*
* Bu üçü sadece tüm gözlem değerleri birbirine eşitse ($x_1 = x_2 = \dots = x_n$) eşit olur.

### B. Çarpıklık Yönünü 3 Saniyede Hatırlama
* **Sağa Çarpık (Pozitif Çarpık):** Kuyruk sağa uzar, büyük uç değerler ortalamayı yukarı çeker:
  $$\text{Mod} < \text{Medyan} < \bar{X}$$
* **Sola Çarpık (Negatif Çarpık):** Kuyruk sola uzar, küçük uç değerler ortalamayı aşağı çeker:
  $$\bar{X} < \text{Medyan} < \text{Mod}$$
* **Simetrik:**
  $$\text{Mod} = \text{Medyan} = \bar{X}$$

---

## 4. Veri Yapıları: Big-O Kestirme Kuralları

1. **Adım artıran / azaltan döngüler:**
   - `i++`, `i+=5`, `i--` $\implies O(n)$
2. **Çarpan / bölen döngüler:**
   - `i *= 2`, `i *= 3`, `i /= 2` $\implies O(\log n)$
3. **Üçgensel iç içe döngüler:**
   - Dış döngü $n$, iç döngü $i$'den $n$'e kadar gidiyorsa:
     $$\text{Adım} = n + (n-1) + \dots + 1 = \frac{n(n+1)}{2} \implies O(n^2)$$
4. **Sabit sınır döngüleri:**
   - Döngü $n$'e değil, sabit bir sayıya bağlıysa (örn. `i < 500`), içeride ne olursa olsun döngünün dış katkısı $O(1)$'dir.

---

## 5. Nesneye Yönelik Programlama (Java)

1. **Stack vs Heap:**
   - `Person p = new Person();` satırında:
     - `p` değişkeni (referans) **Stack** bellektedir.
     - `new Person()` ile oluşturulan nesnenin kendisi **Heap** bellektedir.
2. **JVM Adımları Sırası:**
   - `.java` kaynak kodu $\to$ `javac` derleyici $\to$ `.class` (Bytecode) $\to$ Class Loader $\to$ Bytecode Verifier $\to$ JIT / Interpreter $\to$ CPU makine kodu.
