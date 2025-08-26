def symbol_extractor(s1, digit):
	final = ""
	symbol_trailing_or_leading=""
	asli_symbol=""
	if s1 == 0:
		pass
	else:		
		if digit == 3:
			symbol_trailing_or_leading="C"
			if s1 >= 4 and s1 <= 8:
				asli_symbol="D"
			if s1 == 9:
				asli_symbol="M"
			if s1 <= 4:
				asli_symbol="C"

		elif digit == 2:
			symbol_trailing_or_leading="X"
			if s1 >= 4 and s1 <= 8:
				asli_symbol="L"
			if s1 == 9:
				asli_symbol="C"
			if s1 <= 4:
				asli_symbol="X"
		elif digit == 1:
			print(s1)
			symbol_trailing_or_leading="I"
			if s1 >= 4 and s1 <= 8:
				asli_symbol="V"
			if s1 == 9:
				asli_symbol="X"
			if s1 <= 4:
				asli_symbol="I"

		if s1 > 0 and s1 <= 3:
			for i in range(1, s1+1):
				final += asli_symbol

		if s1 >= 4 and s1 <= 8:
			if s1-5 >= 0:
				final += asli_symbol + symbol_trailing_or_leading*(s1-5)
			else:
				final = symbol_trailing_or_leading*(5-s1) + asli_symbol

		if s1 == 9:
			final = symbol_trailing_or_leading+asli_symbol

	return final

s1=int(input())
s2 = str(s1)
final = ""
c = 0

for i in range(len(s2)-1, -1, -1):
	if i+1 == 4:
		final += "M"*(4-(4-int(s2[0])))
	else:
		final += symbol_extractor(int(s2[::-1][i]), i+1)

print(final)
