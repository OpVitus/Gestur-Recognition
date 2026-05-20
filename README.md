Project 2: Magic Wand

Anforderungen 

Wizard Wand und MicroUSB Kable


Wie wird das Programm genutzt

1. Möchte man den Classifier auf neue Gesten Trainieren, muss zuerst der recordings ordner geleert werden. (Falls bestehender Classifier genutzt werden soll weiter bei Schritt 7.)
3. Danach kann man mit recorder.py neue gesten aufnehmen. Die Anzahl der Gesten sollte ein Mehrfaches von 50 sein damit der training und validation split funktioniert.
4. Die Maximallänge der Gesten wird über die Variable max_record_length bestimmt und nicht zu lang sein, da die Accuracy darunter leiden kann. Die Variable muss in den Scripten classifier_predict.ipynb, sowie classifier_train.ipynb identsich sein.
5. Einträge in der Liste class_names sind für Confusions Matrix und sollten den gewählten Spellnamen entsprechen. Die Variable sollte in den Scripten classifier_predict.ipynb, sowie classifier_train.ipynb identsich sein.
6. Die aufgenommenen Gesten werden in dem Ordner recordings gespeichert.
7. Zum trainieren classifier_train.ipynb ausführen.
8. Sobald eine knnpickle_file vorhanden ist, kann man die Gesten die predicted werden sollen in den Ordner Testing eingefügt werden. (Es können einzelne oder mehrere gesten auf einmal predicted werden)
9. classifier_predict.ipynb ausführen.

Alternativ 
Gesten können sofern knnpickle_file vorhanden ist auch mit wand-duel-client.py und wand-duel-server.py predicted werden. 