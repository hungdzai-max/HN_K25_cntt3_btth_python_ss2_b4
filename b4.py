print("=== HE THONG SANG LOC TIEN PHAU THUAT ===")

# Nhap du lieu dau vao
age = int(input("Nhap tuoi benh nhan: "))
bp = int(input("Nhap huyet ap tam thu: "))
sugar = int(input("Nhap duong huyet: "))

# Kiem tra bay du lieu am (Edge case)
if age < 0 or bp < 0 or sugar < 0:
    print("Du lieu nhap vao khong hop le")

else:
    # Kiem tra dieu kien phau thuat
    if age < 75 and (bp >= 90 and bp <= 140) and sugar < 150:
        print("-> DU DIEU KIEN PHAU THUAT")
    else:
        print("-> TU CHOI PHAU THUAT")
        print("Chi tiet cac chi so khong dat:")
        
        # Kiem tra tung cai de in ra ly do
        if age >= 75:
            print("- Tuoi khong dat (Phai duoi 75 tuoi)")
            
        if bp < 90 or bp > 140:
            print("- Huyet ap khong dat (Phai tu 90 den 140 mmHg)")
            
        if sugar >= 150:
            print("- Duong huyet khong dat (Phai duoi 150 mg/dL)")
