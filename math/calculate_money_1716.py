#print(20/7) -  2.857142857142857
#print(20%7) -  6

class Solution:
    #           1           7
    def sum_week(start: int, days: int) -> int: #(1 + 2 + 3 + 4 + 5 + 6 + 7)
        money = 0 #0
        for day in range(start,days): #1, 7
            print(day)
            money += day #1+2+3+4+5+6+7
        print("money week:",money)
        return money

    def totalMoney(n: int) -> int:
        money = 0
        semanas_c = int(n/7)
        semana_f = n%7
        for semana in range(1,semanas_c+1):
            print("week",semana)
            money += Solution.sum_week(semana, 7+semana)

        print("last_week:",semanas_c+1, " con ", semana_f, " dias ")
        if n%7!=0:   
            money += Solution.sum_week(semanas_c+1,semana_f+semanas_c+1)
        
        print("total:", money)
        return money
        
print(Solution.totalMoney(20))
   
    