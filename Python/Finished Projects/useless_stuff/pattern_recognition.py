while True:
	sequence = list(input('Sequence: '))
	pattern_length = int(input('Pattern Length: '))
	matches = []
	already_found = []
	longest_found_pattern = 0 #only works when there is a single largest pattern
	
	for l in range(pattern_length-2):
		#checking every possible pattern length
		for i in range(len(sequence)):
			#aktuelles muster:
			current_pattern = []
			for b in range(pattern_length):
				if len(sequence) > (i + b):
					current_pattern.append(sequence[i+b])
			#neues muster
			for c in range(len(sequence)):
				current_check = []
				for d in range(pattern_length):
					if len(sequence) > (c+d):
						current_check.append(sequence[c+d])
				if current_check == current_pattern and c != i:
					new = True
					for validation in range(len(already_found)):
						if i == already_found[validation]:
							new = False
					if new:
						current_match = ''.join(current_pattern)
						if len(current_match) > len(str(longest_found_pattern)):
							longest_found_pattern = current_match
						current_match = f'{current_match}:Index: {i}, Length:{pattern_length}'
						matches.append(current_match)
						for n in range(pattern_length):
							already_found.append(i+n)
		pattern_length -= 1

	matches = list(set(matches))
	print(matches)
	print(f'Longest found pattern: {longest_found_pattern}, Length: {len(longest_found_pattern)}')