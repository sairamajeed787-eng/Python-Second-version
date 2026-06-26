import tensorflow as tf
hello = tf.constant('Hello, TensorFlow!')
with tf.v1.Session() as sess:
    result = sess.run(hello)
    print(result.decode())