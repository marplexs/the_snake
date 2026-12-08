
from multiprocessing import Process
import time

def import_the_snake():
    import the_snake

if __name__ == "__main__":
    p = Process(target=import_the_snake)
    start = time.time()
    p.start()
    p.join(1)

    print("Время:", round(time.time() - start, 2), "sec")
    print("Процесс завершился:", not p.is_alive())
    print("Код завершения:", p.exitcode)

    if p.is_alive():
        p.terminate()
        p.join()
