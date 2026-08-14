out = 0
base = [0, 0, 0]
inning = {"number" : 1, "nalf" : "초"}
count_red = {"name" : "red", "count" : 0}
count_bule = {"name" : "red", "count" : 0}
red = input("초공격팀의 이름을 정해주세요: ")
count_red["name"] = red
blue = input("후격팀의 이름을 정해주세요: ")
count_bule["name"] = blue
play = input("경기를 시작하려면 '경기시작'이라고 입력하세요 :")
if play == "경기시작" :
    print(f" {inning["number"]}회 {inning["nalf"]}")
for out in range(3) :
    
    strike = 0
    ball = 0
    if strike == 3 :
        out +=1
        print("삼진 K") #삼진
    elif ball == 4 :
        base.insert(1,1)
        print("볼넷 B") #볼냇
    print("_"*40)
    print("다음 타자")
    while strike < 3 and ball < 4 :
        count= input("스트라이크면 '1' 볼이면 '2' 안타혹은 땅볼이면 3을 입력하세요: ")
        #스트라이크
        if count == "1" :
            strike +=1
            print(f"{strike}스트라이크, {ball}볼")
        #볼
        elif count == "2" :
            ball +=1
            print(f"{strike}스트라이크, {ball}볼")
        #안타_땅볼
        elif count == "3" :
            while True :
                b = input("안타면 '1' 땅볼이면 '2'를 입력하세요: ")
                if b == "1" or b == "2" :
                    break
                else :
                    print("잘못 입력하셨습니다. '1'또는 '2'를 입력해주세요")
                if b == "1" :
                    hit = input("몇루타인지 입력하세요(홈런은 4번):")
                    if hit == "1" :
                        base.insert(1,1)
                    elif hit == "2" :
                        base.insert(2,1)
                    elif hit == "3" :
                        base.insert(3,1)
                    elif hit == 4 :
                        print()
        #입력오류
    else :
        print("잘못입력하셨습니다. 스트라이크면 '1' 볼이면 '2'를 입력해주세요")
        continue