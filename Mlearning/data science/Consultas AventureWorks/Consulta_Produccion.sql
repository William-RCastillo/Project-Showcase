-- CREATE VIEW Produccion_PowerBI as
SELECT
	a.WorkOrderID,
	a.StartDate as FechaInicio,
	a.EndDate as FechaFin,
	a.DueDate as FechaVencimiento,
	d.LocationID,
	d.Name as Location,
	a.ProductID,
	b.Name as producto,
	e.ProductModelID,
	e.Name as ProductModel,
	a.OrderQty as cantidad,
	a.StockedQty as almacenado,
	b.StandardCost as CostoStandard,
	b.ListPrice as preciolista
FROM 
Production.WorkOrder a
JOIN 
Production.Product b ON a.ProductID = b.ProductID
JOIN 
Production.WorkOrderRouting c ON a.WorkOrderID = c.WorkOrderID
JOIN 
Production.Location d ON c.LocationID = d.LocationID
JOIN 
Production.ProductModel e ON b.ProductModelID = e.ProductModelID