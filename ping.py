from ping3 import ping, verbose_ping


def check_ping(host):
    response = ping(host)
    return response if response else False

if __name__ == "__main__":
    host_naam = input("Wat is de host naam?\n")
    print(check_ping(host_naam))