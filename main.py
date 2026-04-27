# masalalarrrq




class Mashina:
    def __init__(self, ism, yosh, kurs):
        self.ism = ism
        self.yosh = yosh
        self.kurs = kurs

    def info(self):
        print(f'ismi: {self.ism}')
        print(f'yoshi: {self.yosh}')
        print(f'kurs: {self.kurs}')

k1 = Mashina("Cobalt", "oq", 2022)
k2 = Mashina("Malibu", "qora", 2023)
k1.info()
k2.info()

