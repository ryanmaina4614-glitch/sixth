import utils, string

# log progress/results so we can review after execution
log = open('result.txt', 'w')
log.write('starting brute check\n')

zip_file='congrats.7z'
dest='.'
# use letters, digits and punctuation
letters = string.ascii_letters + string.digits + string.punctuation

for a in letters:
    for b in letters:
        pwd=a+b+'bcmpda'
        if utils.unzip_with_7z(zip_file,dest,pwd):
            log.write('found ' + pwd + '\n')
            log.close()
            raise SystemExit
log.write('done (no password matched)\n')
log.close()
