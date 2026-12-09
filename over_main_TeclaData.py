import os
import multiprocessing
import sys

# ■ PERMITE EJECUTAR ESTE ARCHIVO DIRECTAMENTE O COMO MÓDULO DEL PAQUETE.
if __package__ in (None, ''):
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from menu.classXindeX import Over_Main
from data_seg.Sdata import Sdata
from datetime import date 
from datetime import time 

dat = {}
permite_nulo = False

def pedir_y_mostrar(**config):
    """Pide un dato independiente y lo muestra si no se ha cancelado."""
    global dat
    dat = Sdata.get_data(**config)
    if dat is not None:
        print(dat)

def sdata_int():
    pedir_y_mostrar(key_dict='int', tipo=int, msg_entrada='INTRODUCE UN ENTERO', permite_nulo=permite_nulo)
def sdata_float():
    pedir_y_mostrar(key_dict='float', tipo=float, msg_entrada='INTRODUCE UN FLOAT', permite_nulo=permite_nulo)
def sdata_str():
    pedir_y_mostrar(key_dict='str', tipo=str, msg_entrada='INTRODUCE UN STRING', permite_nulo=True)
def sdata_bool():
    pedir_y_mostrar(key_dict='bool', tipo=bool, msg_entrada='QUIERES CONTINUAR( V / F )?', permite_nulo=permite_nulo)
def sdata_dni():
    pedir_y_mostrar(key_dict='dni', tipo='DNI', msg_entrada='INTRODUCE DNI (nnnnnnnnA)', permite_nulo=permite_nulo)
def sdata_email():
    pedir_y_mostrar(key_dict='email', tipo='EMAIL', msg_entrada='INTRODUCE email (a@a)', permite_nulo=permite_nulo)
def sdata_ip():
    pedir_y_mostrar(key_dict='ip', tipo='IP', msg_entrada='INTRODUCE IP (127.0.0.1)', permite_nulo=permite_nulo)
def sdata_date():
    pedir_y_mostrar(key_dict='dat', tipo=date, msg_entrada='INTRODUCE FECHA (dd/mm/yyyy)', permite_nulo=permite_nulo)
def sdata_time():
    pedir_y_mostrar(key_dict='hor', tipo=time, msg_entrada='INTRODUCE HORA (HH:MM)', permite_nulo=permite_nulo)
def sdata_list():
    pedir_y_mostrar(key_dict='list', tipo=list, msg_entrada='LISTA SEPARANDO POR COMAS (1,2,3,...)', permite_nulo=permite_nulo)
def sdata_matrix():
    pedir_y_mostrar(key_dict='matrix', tipo='MATRIX', msg_entrada='MATRIZ COMO LISTA DE LISTAS ([[1,2], [3,4]])', permite_nulo=permite_nulo)
def sdata_between():
    pedir_y_mostrar(key_dict='between', tipo='between', msg_entrada=['(V)ERTICAL', '(H)ORIZONTAL'], permite_nulo=permite_nulo, valores_between=['V', 'H'])

def sdata_reset():
    global dat
    Sdata.reset_valores_bydef()
    print(Sdata.VALORES_POR_DEFECTO)

def sdata_get():
    global dat
    valor_bydef = Sdata.get_valor_bydef(tipo=int)    
    print(valor_bydef)

def sdata_set():
    global dat
    valor_bydef = Sdata.set_valor_bydef(tipo=int, valor=17 )    
    print(Sdata.VALORES_POR_DEFECTO)

def switch_permite_null():
    global dat
    global permite_nulo
    if permite_nulo == True:
        permite_nulo = False
    else:
        permite_nulo = True


def info():
    print(""" 
    >>> CLASE ESTÁTICA ENTRA UNA KEY STR Y DEVUELVE UN DICCIONARIO CON VALUE LA ENTRADA X TECLADO 
    CON EL TIPO CORRECTO O VALOR POR DEFECTO O NULO (DEPENDIENDO DE LA CONFIGURACION).

    LOS TIPOS DE DATOS PUEDEN SER: str, int, float, bool, date, time, 'IP', 'DNI', 'EMAIL', 'BETWEEN', 'MATRIX', list, set, tuple.

    EL DICCIONARIO SE PUEDE IR AUTO-INCREMETANDO... INTRODUCIENDO DICC COMO PARAMETRO OPCIONAL DE UN DICCIONARIO QUE EXISTA.

    Ejemplo:
    
    >>> dict_result = Sdata.get_data( key_dict='l', tipo=list , msg_entrada='INTRODUCE LISTA SEPARANDO POR COMAS (1,2,3,...)', permite_nulo=True)
    >>> dict_result = Sdata.get_data( dicc=dict_result , key_dict='pos', tipo='between' , msg_entrada=['VERTICAL', 'HORIZONTAL'], permite_nulo=False)    
    >>> dict_result = Sdata.get_data( dicc=dict_result , key_dict='dat', tipo = date , msg_entrada='INTRODUCE FECHA (dd/mm/yyyy)')    
    >>> print(f'lista: {dict_result['l']} - fecha: {dict_result['dat']} - hora: {dict_result['pos']} ')


    TAMBIEN SE PUEDEN REASIGNAR LOS VALORES POR DEFECTO CON MYSCELANEA : 
    >>> get_valor_bydef(tipo) / set_valor_bydef(tipo, valor) / reset_valores_bydef()


    """)

def main():
    print(f'P R U E B A S   SDATA \n{'='*50}')
 # 1- INSTANCIO EL OBJETO __________________________________________________________________________________
    The_X_Men = Over_Main(tipo_index='a', b_mode_all=True, b_loop=True)
    # 2- CREO LOS MENUS Y SUS FUNCIONES ASOCIADAS _____________________________________________________________
    The_X_Men.addX(titulo='MenuPpal', padre=None, ipadre=None,
                    lst_items=[ ('Swith Permite NULL', switch_permite_null) , ("TYPOS PYTHON",info),("FECHA/HORA",None),("ESPECIALS",None), ('ITERADORES', None), ('BETWEEN',sdata_between), ('MYSCELANEA', None)],
                    )
    The_X_Men.addX(titulo='SUB_TYPOS', padre='MenuPpal', ipadre='TYPOS PYTHON',
                    lst_items=[("INT",sdata_int), ("FLOAT",sdata_float), ("STR",sdata_str), ("BOOL",sdata_bool)])
    The_X_Men.addX(titulo='SUB_FECHA', padre='MenuPpal', ipadre='FECHA/HORA',
                    lst_items=[("DATE",sdata_date), ("TIME",sdata_time)])
    The_X_Men.addX(titulo='SUB_ESPECIALS', padre='MenuPpal', ipadre='ESPECIALS',
                    lst_items=[("DNI",sdata_dni), ("MAIL",sdata_email), ("IP", sdata_ip)])
    The_X_Men.addX(titulo='SUB_ITERADORES', padre='MenuPpal', ipadre='ITERADORES',
                    lst_items=[("LIST",sdata_list), ("TUPLE",sdata_list), ("SET", sdata_list), ("MATRIX", sdata_matrix)])
    The_X_Men.addX(titulo='SUB_MYSCELANEA', padre='MenuPpal', ipadre='MYSCELANEA',
                    lst_items=[("RESET VALOR BY DEF",sdata_reset), ("GET VALOR BYDEF",sdata_get), ("SET VALOR BYDEF",sdata_set)])

    # 3- LLAMO A MYSTYCA PARA VISUALIZAR EL MENU ____________________________________________________________
    retorno = The_X_Men.mystyca(titulo='MenuPpal',
                                head_datapush="| - TECLADO -  ME PIDES TIPO Y YO TE LO DEVUELVO EN UN DICCIONARIO",
                                pad_x=50)
    # XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
    print(f"::: T H E   E N D  en MAIN() ::: {retorno if retorno else 'no retorno'} ")

if __name__ == "__main__":
    multiprocessing.freeze_support()
    os.system('cls')
    main()
