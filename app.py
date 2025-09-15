import plotly.express as px
import pandas as pd

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

données['chiffre_affaire'] = données['prix']*données['qte']
chiffre_affaire_par_produit = données.groupby('produit', as_index=False)['chiffre_affaire'].sum()

figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')
qte_produit = px.pie(données, values='qte', names='produit', title='quantité vendue par produit')
chiffre_affaire_produit = px.pie(chiffre_affaire_par_produit, values='chiffre_affaire', names='produit', title='chiffre d\'affaire par produit')


figure.write_html('ventes-par-region.html')
qte_produit.write_html('ventes-par-produit.html')
chiffre_affaire_produit.write_html('chiffre-d\'affaires-par-produit.html')


print('ventes-par-région.html généré avec succès !')
print('ventes-par-produit.html généré avec succès !')
print('chiffre-d\'affaires-par-produit.html généré avec succès !')
