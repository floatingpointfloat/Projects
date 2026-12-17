def squareroot():
	while True:
		number = input("Number: ")
		digit_accuracy = int(input("Digit-Accuracy: "))
		accuracy = 0
		whole_part_number_length = len(number.split(".")[0])
		whole_part_number = list(number.split(".")[0])
		decimal_part_number = []
		decimal_length = 0
		if len(number.replace(".","")) < len(number):
			decimal_part_number = list(number.rsplit(".")[1])
			decimal_length = len(decimal_part_number)
		
		finished_indexes = 0
		current_result = ""
		difference = 0
		factor2 = 0
		difference = 0
		iterations = 0
		
		#Erster Digit / Pair Berechnung:
		if whole_part_number_length % 2 == 1:
			current = 0
			while True:
				if current**2 <= int(whole_part_number[0]):
					current += 1
				else:
					current -= 1
					current_result = current_result + str(current)
					finished_indexes += 1
					difference = int(whole_part_number[0]) - current**2
					break
					
		else: 
			target = str(whole_part_number[0]) + str(whole_part_number[1])
			current = 0
			while True:
				if current**2 <= int(target):
					current += 1 
				else:
					current -= 1
					current_result = current_result + str(current)
					finished_indexes += 2
					difference = int(target) - current**2
					break
			
		#Restliche ganzzahlige Digits:
		if whole_part_number_length % 2 == 1:
			iterations = int(((whole_part_number_length + 1) / 2) - 1)
		else:
			iterations = int((whole_part_number_length / 2) - 1)
			
		print(f"L:{iterations}")
		
		for i in range(iterations):
			current_factor1 = int(current_result) * 2
			factor2 = 0
			
			next_pair = int(whole_part_number[finished_indexes] + whole_part_number[finished_indexes + 1])
			current_block = difference * 100 + next_pair
			
			while True:
				test_value = (current_factor1 * 10 + factor2) * factor2
				if test_value <= current_block:
					factor2 += 1
				else:
					factor2 -= 1
					difference = current_block - (current_factor1 * 10 + factor2) * factor2
					current_result += str(factor2)
					finished_indexes += 2
					break
					
		#Kommazahlen :)
		if difference != 0:
			finished_indexes = 0
			current_result += "."
			
			while True:
				decimal_part_number += "0"
				decimal_part_number += "0"
				
				current_factor1 = int(current_result.replace(".","")) * 2
				factor2 = 0
				
				next_pair = int(decimal_part_number[finished_indexes] + decimal_part_number[finished_indexes + 1])
				current_block = difference * 100 + next_pair
				
				while True:
					test_value = (current_factor1 * 10 + factor2) * factor2
					if test_value <= current_block:
						factor2 += 1
					else:
						factor2 -= 1
						difference = current_block - (current_factor1 * 10 + factor2) * factor2
						current_result += str(factor2)
						finished_indexes += 2
						accuracy += 1
						break
				if accuracy == digit_accuracy:
					break
			
		print(current_result)

squareroot()