import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from keras.models import Model
from keras.layers import LSTM, Activation, Dense, Dropout, Input, Embedding
from keras.optimizers import RMSprop
from keras.utils import pad_sequences
import joblib


max_words = 1000
max_len = 150
def RNN():
    inputs = Input(name='inputs',shape=[max_len])
    layer = Embedding(max_words,50,input_length=max_len)(inputs)
    layer = LSTM(64)(layer)
    layer = Dense(256,name='FC1')(layer)
    layer = Activation('relu')(layer)
    layer = Dropout(0.5)(layer)
    layer = Dense(4,name='out_layer')(layer)
    layer = Activation('sigmoid')(layer)
    model = Model(inputs=inputs,outputs=layer)
    return model




def loading_weights():
    model = RNN()
    model.load_weights("deploy\models_weights\weights.h5")
    model.compile(loss='sparse_categorical_crossentropy',optimizer=RMSprop(),metrics=['accuracy'])
    
    return model

model = loading_weights()

tok= joblib.load(r"deploy\models_weights\tok")
le=joblib.load("deploy\models_weights\le")

def predict_text(text):
    sequences = tok.texts_to_sequences([text])
    sequences_matrix = pad_sequences(sequences,maxlen=max_len)
    pre= model.predict(sequences_matrix)
    p=[np.argmax(i) for i in pre ]
    
    return le.classes_[p[0]]




    






