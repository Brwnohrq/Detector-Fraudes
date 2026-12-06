import pandas as pd 

investigacao = pd.read_csv("fraudTest.csv")
totalQnt = len(investigacao)
fraudes = investigacao[investigacao["is_fraud"] == 1]
fraudQnt = fraudes["amt"].count()
fraudVlr = fraudes["amt"].sum()
fraudMd = (fraudVlr/fraudQnt)

compraCerta = investigacao[investigacao["is_fraud"] == 0]
compraQnt = compraCerta["amt"].count ()
compraVlr = compraCerta["amt"].sum ()
compraMd = (compraVlr/compraQnt)


print (investigacao.head())
print ("Total em operacoes fraudulentas", fraudQnt)
print ("Total em valores fraudulentos", round(fraudVlr,2))
print ("Media dos valores fraudados", round(fraudMd,2))

print ("Numero de compras certas ", compraQnt)
print ("valor total das compras certas", round(compraVlr,2))
print ("media geral das compras certas", round(compraMd,2))

print ("media da compra certa é ", round(compraMd,2),
       "media da compra fraudade é", round(fraudMd,2),
       "Diferenca entre as duas é de", round(fraudMd/compraMd,2))





