#!/bin/python3
import os

def main():
	for x in range(0,254):
		x = str(x)
		address = '192.168.56.' + x
		os.system(f'ping -c 1 {address}')

if __name__ == '__main__':
	main()
