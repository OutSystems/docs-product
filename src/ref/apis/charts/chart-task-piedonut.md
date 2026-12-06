---
tags:
  - Front-End
  - Mobile app
  - Screens
  - Traditional Web
  - UI
  - Web
  - Widgets
summary: Explore how to create and customize Pie and Donut charts in OutSystems 11 (O11) for both mobile and web applications.
locale: en-us
guid: a5d2d3bd-c18c-4828-b099-a0ce4980fe1e
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma: https://www.figma.com/file/eFWRZ0nZhm5J5ibmKMak49/Reference?node-id=609:467
audience:
  - Developer
  - Front-end developer
outsystems-tools:
  - service studio
coverage-type:
  - remember
  - apply
topic:
  - chart-json-customization
  - configure-pie-chart
---

# Create Pie and Donut Charts

Learn how to create a simple Pie or Donut chart in OutSystems.  
If you are creating your first chart, start with [a Pie Chart with a fixed number of slices](#create-a-pie-chart-with-a-fixed-number-of-slices).

## Create a Pie or Donut Chart with a fixed number of slices

To create a Pie or Donut Chart with a fixed number of slices follow these steps:

1. In **Mobile** applications, drag a **Pie Chart** or **Donut Chart** from the Toolbox to the Screen.  
    In **Web** applications, drag a **Pie Chart** from the Toolbox to the Screen, even if you want to create a Donut Chart. At the end of the procedure [Convert the Pie Chart to a Donut Chart in a Web application](#convert-a-pie-chart-to-a-donut-chart-in-a-web-application)

    ![Screenshot showing how to add a Pie or Donut Chart from the Toolbox to the Screen in OutSystems.](images/pie-01.png "Adding a Pie or Donut Chart to the Screen")

1. On the properties of the chart, click **+** to the left of **SourceDataPointList** to create a list with one data point.

    ![Image illustrating the addition of a new SourceDataPointList for a Pie or Donut Chart in OutSystems.](images/pie-02.png "Creating a Data Point List for the Chart")

    Each data point corresponds to one slice of the pie or donut chart.

1. Click **+** to the left of data point **\[0\]** and set the **Label** and **Value** properties of the data point.
  
    ![Screenshot of the process to set the Label and Value properties for a data point in a Pie or Donut Chart.](images/pie-03.png "Setting Label and Value for a Data Point")
    ![Image showing the configuration options for Tooltip and Color properties of a data point in OutSystems.](images/pie-04.png "Configuring Data Point Properties")

    Optionally, you can also set a **Tooltip** and a **Color** for the [data point](../auto/charts-api.final.md#Structure_DataPoint).  
    Tip: These properties can be set to values that change at runtime, like an Attribute from the List of an Aggregate.

1. To add another data point, repeat steps **2.** and **3.**.

    ![Screenshot demonstrating how to add additional data points to a Pie or Donut Chart in OutSystems.](images/pie-07.png "Adding Multiple Data Points to the Chart")

After publishing your module you can check your chart by opening the screen in browser or device:

![Example image of the final result of a Pie or Donut Chart displayed in a browser or device.](images/pie-result.png "Final Result of the Pie or Donut Chart")

## Create a Pie or Donut Chart with a variable number of slices

Before you start, make sure your List of data points is ready to be used in your chart: each data point must include a label and a numerical value.

To create a Pie or Donut Chart with a variable number of slices follow these steps:

1. In **Mobile** applications, drag a **Pie Chart** or **Donut Chart** from the Toolbox to the Screen.  
    In **Web** applications, drag a **Pie Chart** from the Toolbox to the Screen, even if you want to create a Donut Chart. At the end of the procedure [Convert the Pie Chart to a Donut Chart in a Web application](#convert-a-pie-chart-to-a-donut-chart-in-a-web-application)

    ![Screenshot showing how to add a Pie or Donut Chart from the Toolbox to the Screen in OutSystems.](images/pie-01.png "Adding a Pie or Donut Chart to the Screen")

1. On the properties of the chart, set the **SourceDataPointList** to a List containing the data points for the chart.

    ![Image depicting how to set the SourceDataPointList to a List for a Pie or Donut Chart with variable slices.](images/pie-a02.png "Setting the SourceDataPointList for Variable Slices")

1. Map the **Label** and **Value** of the **SourceDataPointList** to the correct Attributes from the List containing the data points for the chart.

    ![Screenshot showing the mapping of Label and Value from the SourceDataPointList to Attributes in OutSystems.](images/pie-a03.png "Mapping Label and Value for Data Points")

After publishing your module you can check your chart by opening the screen in browser or device.

## Convert a Pie Chart to a Donut Chart in a Web application

To convert a Pie Cart to a Donut Chart in a Web application:

* On the properties of the Pie Chart, click the **+** to the left of **AdvancedFormat** and add the following JSON snippet to the **HighChartsJSON** property:

        "plotOptions: {
            pie: {
                innerSize: '50%'
            }
        }"

    ![Image illustrating the addition of JSON snippet to the HighChartsJSON property to convert a Pie Chart to a Donut Chart.](images/donut-w01.png "Converting a Pie Chart to a Donut Chart")

After publishing your module you can check your chart by opening the screen in browser or device.
