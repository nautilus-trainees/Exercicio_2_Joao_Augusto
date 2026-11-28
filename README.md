# Autor:
Joao Augusto Gonçalves Kallemback

# função:
Criar um nó publisher (number_publisher) que publica em um tópico (numbers) e um nó subscriber + publisher (number_counter) que publica a soma de todos os números tópico(number_counter)

# Pré requisitos:
Ros2, Ubuntu e python3

# Como ultilizar
rode os seguintes comandos:

ros2 run exercicio_1 number_publisher
ros2 run exercicio_1 number_counter

ros2 topic echo /number_counter