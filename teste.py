from unidecode import unidecode
p1 = (input("Você fez prova pra interpol?: ")) 

match p1:
    case "sim":
        op2 = input("Qual a frase correta?: ").lower()
        op2limp = unidecode(op2)
        match op2limp:
            case "feijao com farinha":
                print("Você gabaritou a prova da interpol macaco")
                op2limp = unidecode(op2)
            case "nao sei":
                print("Quandadingle vai te abusar")
            case _:
                print("Escreve alguma coisa")
    case "não":
        print("bahiano")

    