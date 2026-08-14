a = input("타자 이름을 입력하세요")
AVG = float(input(f"{a}의 AVG(타율)을 입력하세요"))
SLG = float(input(f"{a}의 SLG(장타율)을 입력하세요"))
OPS = AVG + SLG
print(f" AVG {AVG} SLG {SLG} OPS {OPS}")
if OPS >=1.0:
    print(f"{a} S등급")
elif OPS >=0.9:
        print(f"{a} A등급")
elif OPS >=0.8:
    print(f"{a} B등급")
elif OPS >=0.7:
    print(f"{a} C등급")
elif OPS >=0.6:
    print(f"{a} D등급")
elif OPS >=0.5:
    print(f"{a} E등급")
elif OPS >=0.4:
    print(f"{a} D등급")