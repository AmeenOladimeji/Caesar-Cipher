def cipher():
    
    print('Caesar Cipher, by Al Sweigart al@inventwithpython.com')
    choose = input('Do you want to (e)ncrypt or (d)ecrypt? ')
    
    ord_holder = 0
    chr_holder = ''
    
    if choose.lower() == 'e':
        key = int(input('Please enter the key (0 to 25) to use. '))
        msg = input('Enter the message to encrypt. ').upper()
        
        for i in range(len(msg)):
            letter = msg[i]
            
            ord_holder = ord(letter) + key
            
                
            if chr(ord_holder) == chr(ord(' ') + key):
                chr_holder += ' '
                
            elif chr(ord_holder) == chr(ord('.') + key):
                chr_holder += '.'
                
            elif chr(ord_holder) > 'Z':
                chr_holder += chr(ord_holder - 26)
                
          
            else:
                chr_holder += chr((ord_holder ))
                
        print(chr_holder)
        print('Full enrypted text copied to clipboard')
        
   
                
    elif choose.lower() == 'd':
        key = int(input('Please enter the key (0 to 26) to use. '))
        msg = input('Enter the message to encrypt. ').upper()   
        
        for i in range(len(msg)):
            letter = msg[i]
            ord_holder = ord(letter) - key
            
            if chr(ord_holder) == chr(ord(' ') - key):
                chr_holder += ' '
                
            elif chr(ord_holder) == chr(ord('.') - key):
                chr_holder += '.'
                
            elif chr(ord_holder) < 'A':
                        chr_holder += chr(ord_holder + 26)            
        
            else:
                chr_holder += chr((ord_holder )) 
                
        print(chr_holder)
        print('Full decrypted text copied to clipboard')        
            
    

            
    
cipher()            
        
    
    
            
        
                
                
            