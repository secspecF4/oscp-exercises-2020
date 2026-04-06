import dnspython

# can implement NS lookup to fetch name servers, or use args to pass via CLI/file with line-separated list
def main():
	# host -t ns megacorpone.com
	# for domain in (host -t axfr $domain):
	# 	results = host -t l $domain
	#	print(results)
	dns.query.tcp(192.168.1.1)
	dns.query.inbound_xfr(HostRecordOf(domain), 

if __name__ == '__main__':
	main()
