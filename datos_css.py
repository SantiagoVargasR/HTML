
# CODIGO CSS DENTRO DEL HTML
'''
<style>
    header { : selector
        background : escoges el color cuadro texto
        color : color letra
    }
style = poder hacer estilos 
header = la seccion de HTML que tu quieres disenar
backgropund = color que quieres ponerle COMO CUADRO 
color = color de TEXTO


selectores CSS 
escribir dentro <h1 id='cabecera'> (id = solo sirve un elemento, debe ser unico)

<style>
    #cabecera {
        background
        color
    }
    

<header class ='green'>
<style>
    .green {
        background: green
    }
.green = todas las secciones quele agrego class con el nombre 'green'
van a cambiar segun el color que yo ponga

<style>
    * { 
        background : green
    }
* = selecciona TODO, GREEN se pondra en color verde todo
    
<styles>
    [cite] {
        backgropund: red
    }

[cite] = todos los que tengan el atributo cite cambian
background = cuadro de texto rojo

'''

#CODIGO EN SOLO LA PAGINA CSS

'''
VAMOS A CONECTAR LOS DOS ARCHIVOS DE HTML Y CSS
En HTML vamos a poner en la cabeza <head>

<link (rel)='stylesheet' (href)='estilos.css'>
rel = hoja de estilo
stylesheet = por defecto
href = nombre del archivo que nombraste

h1 {
    font-size: 20px;
}
font-size= tamano especifico de la fuente
20px = 20 pixeles

h1 {
    font-size: 25px;
    font-family: sans-serif;
    font-weight: bold;
}

size = tamano letra
font-family: sans-serif; = fuente letra
font-weight: bold; = grosor letra

font : bold 14px sans-serif; = es lo mismo que arriba

header,section,footer,aside,nav,article {
    border: 1px solid black;
}

border = bordeado
1px = tamano
solid = borde sea solido notable grueso
black = color

display: block = uno este debajo del otro

text-align: left; = poscicion del texto

.agrupar {
    margin: auto;
    background: gray;
    width: 1500px;
}

.agrupar = el nombre que puse de la clase
margin = cuadrado de margen
width = ancho

padding: 40px; = dalineado o espaciado

* {
    margin: 0;
    padding: 0;
}
margin = margen
padding = espacio entre texto

.li{
list-style: none; = quitar el stilo de la lista que tiene por defecto
(osea quitar los puntos que crea el li)
}

float: right = flota y pierde el orden y escoges su posicion
clear: both; = quita la opcion de flotar y permite ordenar textos en los lados

margin: 20px 0; = aplicas una margen PERO SI PONES DOS NUMEROS
(20px) = margen arriba y abajo
(0) = aplicas margen en los lados

display: block; = separar elemento que esten juntos de lado


'''