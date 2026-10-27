# Lineer Denklem Sistemlerinin Çözümü

Bu bölümde $n$ bilinmeyenli $n$ lineer eş zamanlı cebirsel denklemlerin çözümü verilecektir.

  

Doğrusal denklem sistemleri; birçok mühendislik ve fen bilimleri problemlerinin yanı sıra sosyal bilimler, iş ve ekonomi problemlerinin matematiksel uygulamaları ile yakından ilişkilidir.

  

Cebirsel denklem sisteminin genel gösterimi aşağıda verilmiştir:

  

$$\begin{aligned} a_{11} x_1 + a_{12} x_2 + \dots + a_{1n} x_n &= b_1 \\ a_{21} x_1 + a_{22} x_2 + \dots + a_{2n} x_n &= b_2 \\ &\;\;\vdots \\ a_{n1} x_1 + a_{n2} x_2 + \dots + a_{nn} x_n &= b_n \end{aligned}$$

Burada $a_{ij}$ katsayıları ve $b_i$ değerleri bilinenleri, $x_i$ ise bilinmeyenleri temsil eder.

  

### Matris Notasyonu

Yukarıdaki denklem sistemi matris formunda:

  

$$\begin{pmatrix} a_{11} & a_{12} & \dots & a_{1n} \\ a_{21} & a_{22} & \dots & a_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ a_{n1} & a_{n2} & \dots & a_{nn} \end{pmatrix} \begin{pmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{pmatrix} = \begin{pmatrix} b_1 \\ b_2 \\ \vdots \\ b_n \end{pmatrix}$$

kısaca **$AX = B$** biçiminde yazılabilir.

  

### Doğrudan ve Dolaylı (İteratif) Yöntemler

Lineer cebir ve matematik derslerinde denklem sistemlerinin doğrudan çözüm yöntemleri (Gauss eliminasyonu, Cramer kuralı vb.) verilmiştir. Bu derste $n$ bilinmeyenli $n$ tane denklemin çözüm vektörünü dolaylı yoldan yaklaşık olarak bulabilmek için sayısal yöntemler ele alınacaktır.

  

Lineer denklem sistemlerinin çözümünde sistem boyutu oldukça büyük ise matris işlemleri kullanılarak yapılan yok etme metotları, temel aritmetik işlemlerin çokluğundan ve yuvarlama hatalarının birikmesinden dolayı tercih edilmez. Bu durumda **iterasyon yöntemleri** tercih edilir.

  

Yöntemde:

  

1. Çözümlere bir başlangıç tahmini ile başlanır ($x^{(0)}$).
    
      
    
2. Bu değerler denklemlerde yerine konularak adım adım yeni tahmin değerleri elde edilir.
    
      
    
3. Birbirini takip eden yaklaşık değerler arasındaki mutlak fark belirlenen toleranstan ($\varepsilon$) küçük oluncaya kadar işleme devam edilir:
    
      
    
    $$\vert{}x_i^{(k+1)} - x_i^{(k)}\vert{} < \varepsilon$$
    

Bu yöntem aynı zamanda **eş zamanlı yer değiştirme yöntemi** (_Simultaneous Displacement Method_) olarak da bilinir.

  

### 1) Jacobi İterasyon Yöntemi

Basit ve anlaşılır olması açısından 3 bilinmeyenli 3 denklem sistemini ele alalım:

  

$$\begin{aligned} a_{11} x_1 + a_{12} x_2 + a_{13} x_3 &= b_1 \\ a_{21} x_1 + a_{22} x_2 + a_{23} x_3 &= b_2 \\ a_{31} x_1 + a_{32} x_2 + a_{33} x_3 &= b_3 \end{aligned}$$

Burada $a_{11}, a_{22}$ ve $a_{33}$ katsayılarının ilgili denklemlerin mutlak değerce en büyük katsayıları olduğunu varsayıyoruz. Bu varsayım yöntemin yakınsama (çözülebilirlik) şartıdır (**Kesin Köşegen Baskınlık**):

  

$$\begin{aligned} \vert{}a_{11}\vert{} &> \vert{}a_{12}\vert{} + \vert{}a_{13}\vert{} \\ \vert{}a_{22}\vert{} &> \vert{}a_{21}\vert{} + \vert{}a_{23}\vert{} \\ \vert{}a_{33}\vert{} &> \vert{}a_{31}\vert{} + \vert{}a_{32}\vert{} \end{aligned}$$

Jacobi iterasyon yöntemi bu koşullar sağlandığında geçerlidir. Her denklemden ilgili köşegen bilinmeyeni çekilirse iterasyon formülleri şu şekilde elde edilir:

  

$$\begin{aligned} x_1^{(k+1)} &= \frac{1}{a_{11}} \left( b_1 - a_{12} x_2^{(k)} - a_{13} x_3^{(k)} \right) \\ x_2^{(k+1)} &= \frac{1}{a_{22}} \left( b_2 - a_{21} x_1^{(k)} - a_{23} x_3^{(k)} \right) \\ x_3^{(k+1)} &= \frac{1}{a_{33}} \left( b_3 - a_{31} x_1^{(k)} - a_{32} x_2^{(k)} \right) \end{aligned}$$

> **Not:** Üst indis olan $(k)$ iterasyon sayısını temsil eder. $(0)$ olması durumu $x_i$'lerin başlangıç kabul değerlerini ifade eder.
> 
>   

#### Genel $N \times N$ Formülü:

$$x_i^{(k+1)} = \frac{1}{a_{ii}} \left\{ b_i - \left( \sum_{j=1}^{i-1} a_{ij} x_j^{(k)} + \sum_{j=i+1}^{N} a_{ij} x_j^{(k)} \right) \right\}, \quad i = 1, 2, \dots, N$$

### Örnek Problem

Aşağıdaki denklem sistemini ele alalım:

  

$$\begin{aligned} 15x - 3y - 2z &= 85 \\ 2x + 10y + z &= 51 \\ x - 2y + 8z &= 5 \end{aligned}$$

**Köşegen Baskınlık Kontrolü:**

  

- 1. Satır: $\vert{}15\vert{} > \vert{}-3\vert{} + \vert{}-2\vert{} \implies 15 > 5$ ✓
        
          
        
- 2. Satır: $\vert{}10\vert{} > \vert{}2\vert{} + \vert{}1\vert{} \implies 10 > 3$ ✓
        
          
        
- 3. Satır: $\vert{}8\vert{} > \vert{}1\vert{} + \vert{}-2\vert{} \implies 8 > 3$ ✓
        
          
        

Koşul sağlandığı için sistem Jacobi iterasyon yöntemiyle çözülebilir. İterasyon bağıntıları:

$$\begin{aligned} x^{(k+1)} &= \frac{1}{15} \left( 85 + 3y^{(k)} + 2z^{(k)} \right) \\ y^{(k+1)} &= \frac{1}{10} \left( 51 - 2x^{(k)} - z^{(k)} \right) \\ z^{(k+1)} &= \frac{1}{8} \left( 5 - x^{(k)} + 2y^{(k)} \right) \end{aligned}$$