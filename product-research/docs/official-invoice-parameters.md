# Invoice Parameters

- **Source URL:** https://developer.servicechannel.com/guides/invoices/invoice-parameters/
- **Source Type:** Official Vendor
- **Format:** HTML (extracted Markdown)
- **Retrieved:** 2026-12-23

---

Use this table as a reference to correctly fill out the body of the request to create an invoice. Please note that this table explains only parameters used in the example requests in our guides. To get the full model and parameter descriptions, see Swagger API Reference .

| Parameter | Â | Data type | Description |
| InvoiceNumber | Â | String | The invoice identifier. Must be unique for each invoice. |
| WoIdentifier | Â | String | The work order identifier. For providers : TrackingNumber or WorkOrderNumber For subscribers : TrackingNumber or PurchaseNumber |
| InvoiceTax | Â | Number | The amount of the tax. |
| InvoiceTotal | Â | Number | The total amount of the invoice. Must be less than or equal to the work order NTE. InvoiceTotal = LaborAmount + MaterialAmount + TravelAmount + FreightAmount + OtherAmount + InvoiceTax |
| InvoiceText | Â | String | The detailed description of the work completed. |
| InvoiceAmountsDetails | Â | Object | The list of the invoice charges. |
| Â | LaborAmount | Number | The amount of the labor charge. Must equal Labors.Amount . |
| Â | MaterialAmount | Number | The amount of the material charge. Must equal Materials.Amount . |
| Â | TravelAmount | Number | The amount of the trip charge. |
| Â | FreightAmount | Number | The amount of the freight charge. |
| Â | OtherAmount | Number | The amount of other charges. When you add this parameter, also specify InvoiceAmountsDetails.OtherDescription . |
| Â | OtherDescription | String | The description of other charges. Must not be empty if InvoiceAmountsDetails.OtherAmount is specified. Valid values : Discount , Management Fee , Markup , Overhead & Profit , Rental Fee , Subcontractor Cost , Shipping & Handling . Valid values for the Maintenance WO category : Agreed Price and all values mentioned above. |
| InvoiceTaxesDetails | Â | Object | The list of the invoice taxes. LaborTax + MaterialTax + TravelTax + FreightTax + OtherTax = InvoiceTax |
| Â | LaborTax | Number | The amount of the labor tax. |
| Â | MaterialTax | Number | The amount of the material tax. |
| Â | TravelTax | Number | The amount of the travel tax. |
| Â | FreightTax | Number | The amount of the freight tax. |
| Â | OtherTax | Number | The amount of other taxes. |
| Tax2Details | Â | Object | The information on the additional tax. Only invoices for Canadian locations can have Tax2Details . |
| Â | Tax2Amount | Number | The amount of the additional tax. |
| Â | Tax2Name | String | The name of the additional tax, for example, VAT , HST , PST , or QST . |
| Labors | Â | Array of objects | The information on labor. Add a separate object for each worker. When two or more workers have the same SkillLevel , LaborType , and HourlyRate , use one object and specify NumOfTech . |
| Â | SkillLevel | String | The skill level of a worker. Valid values : 1	Supervisor 2	Technician 3	Helper |
| Â | LaborType | String | The type of the pay rate. Valid values : 1	Regular 2	Overtime 3	Double time |
| Â | NumOfTech | String | The number of workers. |
| Â | HourlyRate | Number | The worker hourly rate. |
| Â | Hours | Number | Total hours the worker spent to complete the work order. |
| Â | Amount | Number | The amount of the labor charge. The sum of all Amount parameters in the Labors array must equal InvoiceAmountsDetails.LaborAmount . |
| Materials | Â | Array of objects | The information on the materials used. Add a separate object for each material. |
| Â | Description | String | The name or description of the material. Length limit is 100 symbols. |
| Â | PartNum | String | The part, serial, or manufacturer number of the material. Length limit is 100 symbols. |
| Â | UnitType | String | A unit of measurement. Valid values : 1 â Each; 2 â Box; 3 â Feet; 4 â Sqft; 5 â Lbs; 6 â Gal; 7 â Oz Default value : 1 |
| Â | UnitPrice | Number | The price per unit. |
| Â | Quantity | Number | The quantity of the material. |
| Â | Amount | Number | The amount of the material cost. The sum of all Amount parameters in the Materials array must equal InvoiceAmountsDetails.MaterialAmount . |
| Others | Â | Array of objects | The information on other charges. Add a separate object for each charge. Note: Available with the InvoiceMultipleOtherLineItems feature flag. |
| Â | Description | String | The note or comment for the other charge.  Corresponds to the Comments field in the UI. The length limit is 100 symbols. |
| Â | Type | String | The type of the other charge. Corresponds to the Description drop-down list with predefined options in the UI. Default values : Discount , Management Fee , Markup , Overhead & Profit , Rental Fee , Shipping & Handling , Subcontractor Cost To get the list of available other options of a particular subscriber, run the GET/invoices/{subscriberId}/OtherChargeOptions/{category} method. |
| Â | Amount | Number | The amount of the other charge. The sum of all Amount parameters in the Others array must equal InvoiceAmountsDetails.OtherAmount . |
| Travels | Â | Array of objects | The information on travel charges. Add a separate object for each charge. Note: Available with the InvoiceTravelCharges feature flag. |
| Â | Description | String | Free text describing the trip charge. The length limit is 100 characters. |
| Â | UnitType | String | The unit of measurement. Default value: Each . |
| Â | UnitPrice | Number | The price per unit. |
| Â | Quantity | Number | The quantity of units. |
| Â | Amount | Number | The amount of the trip cost. The sum of all Amount parameters in the Travels array must equal InvoiceAmountsDetails.TravelAmount . |