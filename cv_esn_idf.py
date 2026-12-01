"""CV ESN 2 pages, variante Île-de-France (ESN et cabinets parisiens).

Même contenu que cv_esn.py (version Orléans) ; seule la ligne de localisation change.
"""
import cv_esn

cv_esn.CV["contact"] = [
    "Orléans | Mobilité Île-de-France | Disponibilité immédiate",
    cv_esn.CV["contact"][1],
]

if __name__ == "__main__":
    for path in cv_esn.build("CV_NicolasQiGUO_ESN_IDF"):
        print(path)
