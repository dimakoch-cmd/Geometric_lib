import math


def area(r):
    '''Принимает радиус r (float), возвращает прощадь круга (flaot).
	Пример:
		>>  area(4)
		50,265482457436691815402294132472
    '''
    return math.pi * r * r

def perimeter(r):
    '''Принимает радиус r (float), возвращает длину окружности (flaot).
        Пример:
                >>  area(5)
                31,415926535897932384626433832795
    '''
    return 2 * math.pi * r

