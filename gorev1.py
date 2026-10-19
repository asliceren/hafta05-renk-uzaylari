# -*- coding: utf-8 -*-
import cv2
import matplotlib.pyplot as plt

image = cv2.imread("renklifoto.jpg")
if image is None:
    print("Hata: 'renklifoto.jpg' bulunamadi!")
    exit()

kanallar = ("b", "g", "r")
renkler = ("blue", "green", "red")
etiketler = ("Mavi Kanal", "Yesil Kanal", "Kirmizi Kanal")

plt.figure(figsize=(9, 5))
plt.title("renklifoto.jpg - BGR Histogrami")
plt.xlabel("Piksel Degeri (0 - 255)")
plt.ylabel("Piksel Sayisi")

for i, col in enumerate(kanallar):
    hist = cv2.calcHist([image], [i], None, [256], [0, 256])
    plt.plot(hist, color=renkler[i], label=etiketler[i], linewidth=1.5)
    plt.xlim([0, 256])

plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.savefig("renklifoto_histogram.png")
plt.show()

cv2.imshow("Renkli Foto", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.destroyAllWindows()
