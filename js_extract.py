#!/bin/python3
import re
def main():
	log = open("access_log.txt", "r")
	out = open("out.txt", "w")

	for line in log:
		result = re.search('[A-Za-z0-9.]*\.js', line)
		try:
			x = result.group(0)
		except:
			pass
		else:
			out.write(result.group(0))
			out.write('\n')
	log.close()
	out.close()

	out = open('out.txt', 'r')
	buf = open('buf.txt', 'w')
	res = []
	for line in out:
		if(res.count(line) < 1):
			res.append(line)
	res.sort()
	for result in res:
		print(result)
		buf.write(result)
	buf.close()
	out.close()

if __name__ == '__main__':
	main()
