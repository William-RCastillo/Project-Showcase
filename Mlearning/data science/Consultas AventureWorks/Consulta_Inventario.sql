-- CREATE VIEW Inventario_powerBi as
SELECT 
	T1.ModifiedDate as FechaEntrada,
	T1.ProductID,
	T2.Name as Producto,
	T4.ProductModelID,
	T4.Name as Productline,
	T3.LocationID,
	T3.Name as Location,
	T1.Quantity
FROM 
Production.ProductInventory T1
join 
Production.Product T2 on T1.ProductID = T2.ProductID
join 
Production.Location T3 on T1.LocationID = T3.LocationID
join 
Production.ProductModel T4 on T2.ProductModelID = T4.ProductModelID
