from flask import Flask, render_template,request
app=Flask(__name__)
HTML="""
<!DOCTYPE html>
<html lang="tr">
<head>
   <meta charset="UTF-8">
   <title>Vücut Kütle İndeksi Hesaplama</title>
</head>
<body style="text-align:center; font-family:sans-serif;">
    <h1>Vücut Kütle İndeksi (VKİ) Hesaplayıcı</h1>
    <form method="post">
       <label>Kilonuz (kg):</label><br>
       <input type="number" name="kilo" step="0.1" required><br><br>
       <label>Boyunuz (cm):</label><br>
       <input type="number" name="boy" step="0.1" required><br><br>
       <button type="submit">Hesapla</button>
    </form>
    {sonuc}
</body>
</html>
"""
@app.route("/", methods=["GET","POST"])
def index():
    sonuc=""
    if request.method=="POST":
      try:


           kilo=float(request.form["kilo"])
           boy_cm=float(request.form["boy"])
           boy=boy_cm/100
           if boy<=0 or kilo<=0:
                 sonuc="<p>Geçersiz sayı! Lütfen geçerli bir sayı giriniz.</p>"
           else:
                vki=kilo/boy**2
                if vki<18.5:
                   kategori="Zayıf"
                elif 18.5<= vki <25:
                   kategori="Normal kilolu"
                elif 25<= vki < 30:
                   kategori="Fazla kilolu"
                else:
                   kategori="Obez"
                sonuc=f"<h3>VKİ: {vki:.2f} - {kategori}</h3>"
      except:
            sonuc="<p>Hata oluştu. Lütfen geçerli değerler girin.</p>"
    return HTML.format(sonuc=sonuc)
if __name__=="__main__":
     app.run(debug=True)
      