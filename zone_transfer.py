#!/bin/python3
import sys
import dns.message
import dns.query

def main():
	if len(sys.argv) > 1:
		print("domain = " + sys.argv[1])
		domain = sys.argv[1]
	else:
		domain = 'zonetransfer.me'
	# fetch NS
	q_ns = dns.message.make_query(domain, 'ns') # returns a dns.message.QueryMessage. Works with dns.query despite it requiring a dns.message.Message object because QueryMessage is built atop of message.Message
	a_ns = dns.query.tcp(q_ns, '192.168.1.1') #router is my resolver.
	a_ns_rdataset = dns.rrset.RRset.to_rdataset(a_ns.answer[0])
	
	id = 0
	while id < len(a_ns_rdataset):
		# fetch A
		name_server = str(a_ns_rdataset[id])
		q_a = dns.message.make_query(name_server, 'A')
		a_a = dns.query.udp(q_a, '192.168.1.1')
		a_a_rdataset = dns.rrset.RRset.to_rdataset(a_a.answer[0]) #clean ip list, assume only 1 ip/ns
		# fetch AXFR
		q_axfr = dns.message.make_query(domain, 'axfr')
		q_axfr_ans = dns.query.tcp(q_axfr, str(a_a_rdataset[0]))
		print(f'Attempted Zone Transfer against: {domain}:{str(a_a_rdataset[0])}\n Results: {q_axfr_ans}')
		id += 1
	print("\n\n---- All ANSs tested ----")
if __name__ == '__main__':
	main()
