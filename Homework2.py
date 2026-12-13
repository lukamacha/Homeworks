# side1 = int(input("მართკუთხა სამკუთხედის პირველი კათეტის სიგრძე: "))
# side2 = int(input("მართკუთხა სამკუთხედის მეორე კათეტის სიგრძე: "))

# print("ჰიპოტენუზა: ", side1 ** 2 + side2 ** 2 )
# print("ფართობი: ", 1/2 * side1 * side2)


Tseconds = int(input("წამების რაოდენობა: "))
hours = (Tseconds // 3600)
minutes = ((Tseconds % 3600) // 60)
seconds = Tseconds % 60
print(Tseconds, "წამი არის",hours, "საათი", minutes , "წუთი" , seconds,  "წამი")