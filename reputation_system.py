reputation_db = {}

def update_reputation(ip):

    if ip not in reputation_db:
        reputation_db[ip] = 1
    else:
        reputation_db[ip] += 1

    print("Risk score:", reputation_db[ip])

    return reputation_db[ip]