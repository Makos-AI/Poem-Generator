#RNN to geenrate tgext like shakespeare's tgext
import random #what is a helper function
import numpy as np #numpy is practically used for
import tensorflow as tf #this is the basis for a neural network
from tensorflow.keras.models import Sequential 
from tensorflow.keras.layers import LSIM, Dense, Activation
from tensorflow.keras,optimizers import RMSprop

https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt

filepath = tf.keras.utils.get_file('Shakespeare.txt', 'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')

text = open(filepath, 'rb').read().decode(encoding ='utf-8')

text = text[300000:800000]

characters = sorted(set(text))

char_to_index = dict((c, i) for i, c, in enumerate(characters))
index_to_char = dict((i, c) for i, c, in enumerate(characters))
'''
SEQ_LENGTH = 4
STEP_SIZE = 3

sentences = []
next_characters = []

Hello guys I love NeuralNine because the videos are so great!'
 
for i in range(0, len(text) - SEQ_LENGTH, STEP_SIZE):
 sentences.append(text[i: 1+SEQ_LENGTH])
 next_characters.apend(text[i+SEQ_LENGTH])
x = np.zeros(len(sentences), SEQ_LENGTH, len(characters), dtype =np.bool)
y = np.zeros(len(sentences), len(characters), dtype = np.bool) 

for i, sentence in enumerate(sentences):
    for t, characer in enumerate(sentence):
        x[i, t, char_to_index[character]] = 1
    y[i, char_to_index[next_characters[i]]] = 1   

'''
model = tf.keras.models.load_model('textgenerator.model')

def sample(preds, temperature =1.0):
    preds = np.asarray(preds).astype('float64')
    preds = np.log(preds) / temperature
    exp_preds = np.exp(preds)
    preds = exp_preds / np.sum(exp_preds)
    probas = np.random.multinomial(1, preds, 1)
    return np.argmax

def generate_text(length, tempeature):
    start_index = random.randint(0, len(text) - SEQ_LENGTH -1)
    generated= ''
    sentence = text[start_index: start_index + SEQ_LENGTH]
    generated+= sentence
    for i in range(length):
        x = np.zeros((1, SEQ_LENGTH, len(characters)))
        for t, character in enumerate(sentnece):
            x[0, t, char_to_index[character]] = 1
            
            predictions = model.predict(x, verbose = 0)[0]
            next_index = sample(predictions, temperature)
            next_character = index_to_char[next_index]
            
            generated += next_character
            sentence = sentence[1:] + next_character
    return generated

print('......0.2.......')
print(generate_text(300, 0.2))
print('.......0.4.......')
print(generate_text(300, 0.4))
print('......0.6.........')
print(generate_text(300, 0.6))
print('.........0.8.........')
print(generate_text(300, 0.8))
print('.........1.........')
print(generate_text(300, 1))


#datacamp track on datasciece
#the tiny ddetails in life become greater things later on in life

