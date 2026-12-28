"""Le même mot, dans quatre phrases : ses nombres avant et après les douze couches."""
import torch
from modele import charger, tokenizer

PHRASES = ["Le prélèvement est passé deux fois sur mon compte bancaire.",
           "La banque a débité mon compte deux fois.",
           "Merci de m'envoyer le compte rendu de la visite.",
           "Je compte passer au dépôt demain."]
modele = charger()


def nombres_du_mot(phrase, mot="▁compte"):
    entrees = tokenizer(phrase, return_tensors="pt")
    place = tokenizer.convert_ids_to_tokens(entrees["input_ids"][0]).index(mot)
    with torch.no_grad():
        etats = modele(**entrees, output_hidden_states=True).hidden_states
    return etats[0][0, place], etats[-1][0, place]


reference = nombres_du_mot(PHRASES[0])
for phrase in PHRASES[1:]:
    avant, apres = (torch.cosine_similarity(a, b, dim=0) for a, b in zip(reference, nombres_du_mot(phrase)))
    print(f"avant {avant:.2f}  après {apres:.2f}  {phrase}")
