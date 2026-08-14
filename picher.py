while True :
    print("이 프로그램은 오류가 있을 수 있습니다")
    #선수 이름
    name = input("선수의 이름을 입력하세요(끝내고 싶으면 a): ")
    if name == "a" :
        break
    while True :
        player = input("역할을 입력하세요(투수/타자): ")
        if player == "투수" or player == "타자" :
            break
        else :
            print("잘못 입력되었습니다. '투수' 혹은 '타자'만 입력해 주세요")
    #투수
    if player == "투수" :
        while True :
            POS = input("투수의 보직을 입력하세요(선발/구원)")
            if POS == "선발" or POS == "구원" :
                break
            else :
                print("잘못 입력되었습니다. '선발' 혹은 '구원'만 입력해 주세요")
        focus = input("투수의 제구력을 보고싶으면 '제구력'을 전체적인 등급을 보고싶다면 등급을 입력해주세요: ")
        if focus == "제구력" :
            BBnine =float(input(f"{name}의 BB/9(9이닝당 볼넷)을 입력하세요: "))
            #제구력_선발
            if POS == "선발" :
                if BBnine <= 1.80 :
                    print(f"{name}는 S급입니다")
                elif BBnine <= 2.50 :
                    print(f"{name}는 A급입니다")
                elif BBnine <= 3.30 :
                    print(f"{name}는 B급입니다")
                elif BBnine <= 4.00 :
                    print(f"{name}는 C급입니다")
                elif BBnine <= 4.80 :
                    print(f"{name}는 D급입니다")
                else:
                    print(f"{name}는 E급입니다")
                        

            #제구력_구원
            elif focus == "제구력" and POS =="볼팬" :
                if BBnine <= 1.50 :
                    print(f"{name}는 S급입니다")
                elif BBnine <= 2.50 :
                    print(f"{name}는 A급입니다")
            elif BBnine <= 2.20 :
                    print(f"{name}는 B급입니다")
            elif BBnine <= 3.80 :
                print(f"{name}는 C급입니다")
            elif BBnine <= 4.80 :
                print(f"{name}는 D급입니다")
            else:
                print(f"{name}는 E급입니다")
                        
            #ERA_WHIP
        if focus == "등급" :
            ERA = float(input(f"{name} 의 ERA(평균자책점)을 입력하세요: "))
            WHIP = float(input(f"{name}의 WHIP(이닝당 안타 및 볼냇 허용률)을 입력하세요: "))
            print(f"{POS} ERA {ERA} WHIP {WHIP}")
            #ERA_WHIP_선발
            if POS == "선발" :
                if ERA <= 3.60 and WHIP < 1.30 :
                    print(f"{name}는 S급입니다")
                elif ERA <= 4.10 and WHIP <=1.40 :
                    print(f"{name}는 A급입니다")
                elif ERA <= 4.70 and WHIP <=1.50 :
                    print(f"{name}는 B급입니다")
                elif ERA <= 5.30 and WHIP <=1.65 :
                    print(f"{name}는 C급입니다")
                elif ERA <= 6.00 and WHIP <=1.80 :
                    print(f"{name}는 D급입니다")
                else :
                    print(f"{name}는 E급입니다")
                        

            #ERA_WHIP_구원
            if POS == "구원"  :
                if ERA <= 2.00 and WHIP < 1.05 :
                    print(f"{name}는S급입니다")
                elif ERA <= 3.00  and WHIP <= 1.20 :
                    print(f"{name}는 A급입니다")
                elif ERA <= 4.00 and WHIP <= 1.35 :
                    print(f"{name}는 B급입니다")
                elif ERA <= 5.00 and WHIP <= 1.50 :
                    print(f"{name}는 C급입니다")
                elif ERA <= 6.00 and WHIP <=1.70 :
                    print(f"{name}는 D급입니다")
                else :
                    print(f"{name}는 E급입니다")
                        
    #타자
    if player == "타자":
            ROLE = input(f"{name}의 포디션을 입력하세요: ")
            AVG = float(input(f"{name}의 AVG(타율)을 입력하세요: "))
            OBP = float(input(f"{name}의 OBP(출루율)을 입력하세요: "))
            SLG = float(input(f"{name}의 SLG(장타율)을 입력하세요: "))
            OPS = OBP + SLG
            print(f"{ROLE} 타율 {AVG} 출루율 {OBP} 장타율 {SLG} OPS {OPS}")
            if OPS >= 1.0 :
                print(f"{name}는 S급입니다")
            elif OPS >= 0.9 :
                print(f"{name}는 A급입니다")
            elif OPS >= 0.8 :
                print(f"{name}는 B급입니다")
            elif OPS >= 0.7 :
                print(f"{name}는 C급입니다")
            elif OPS >= 0.6 :
                print(f"{name}는 D급입니다")
            else:
                print(f"{name}는 E급입니다")