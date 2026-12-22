---
tags:
  - Data
  - Front-End
  - UI
  - Widgets
summary: Learn how to create and customize a radar chart in OutSystems 11 (O11) using fixed or variable data and series styling options.
locale: en-us
guid: C623895D-2A0A-4259-9B65-88C68142E2C9
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma: https://www.figma.com/file/eFWRZ0nZhm5J5ibmKMak49/Reference?node-id=2534:4614
audience:
  - Developer
  - Front-end developer
outsystems-tools:
  - service studio
coverage-type:
  - remember
  - apply
topic:
  - configure-radar-chart
isautopublish: true
---

# Radar chart

This example shows how you can create a simple radar chart with multiple series types.

1. From the Toolbox, drag the **Radar Chart** widget to the Screen.

    ![Screenshot showing the Radar Chart widget being dragged onto the screen in the development environment](images/chartradardrag-ss.png "Dragging Radar Chart Widget")

1. On the **Properties** tab, click **[+]** to expand the **DataPointList** property.

    ![Screenshot of the Properties tab with the DataPointList property expanded to show options](images/chartradar-expand-ss.png "Expanding DataPointList Property")

1. Click **+[0]** and set the **Label** and **Value** properties using [fixed data](chart-data-v2.md#populate-your-chart-with-fixed-data) or [variable data](chart-data-v2.md#populate-your-chart-with-variable-data).

    This example uses fixed data. These properties define the first data point. Each data point corresponds to a point on the radar chart.  

    ![Screenshot illustrating how to set the Label and Value properties for a data point in the Radar Chart](images/chartradar-datapoint-ss.png "Setting Data Point Properties")

1. Set the **SeriesName** property.

    ![Screenshot showing the SeriesName property field in the Radar Chart widget's Properties tab](images/chartradar-seriesname-ss.png "Setting SeriesName Property")

1. To add more data points, repeat steps 2 and 3.

    ![Screenshot demonstrating how to add more data points to the Radar Chart by repeating previous steps](images/chartradar-extra-datapoints-ss.png "Adding Additional Data Points")

1. To customize a Series, in the AddOns placeholder, click **SeriesStyling** and on the **Properties** tab, set the **SeriesName** property to the Series you want to customize (in this example, Series 3).

    ![Screenshot of the SeriesStyling option in the AddOns placeholder used to customize a series in the Radar Chart](images/chartradar-customize-series-ss.png "Customizing a Series in Radar Chart")

1. To customize the Series type, on the **Properties** tab, set the **SeriesType** to **Entities.SeriesType.Area**. This sets the Series type to Area.  

    ![Screenshot showing the SeriesType property set to Entities.SeriesType.Area in the Radar Chart Properties tab](images/chartradar-series-type-ss.png "Setting Series Type to Area")

After following these steps, you can publish your module:

![Image of the final Radar Chart result after publishing the module](images/chartradar-result-ss.png "Final Radar Chart Result")

## `MaxValue` of the `X-axis` on a radar chart

On a radar chart, the X-axis is circular. When you add the **ChartXAxis** add-on to a radar chart, its **MaxValue** property sets the number of slots around the circle, not the last category shown as on a Line, Column, Bar, or Area Chart.

The chart draws the categories as follows, depending on the **MaxValue** you set:

* `0`, the default: the chart sizes the axis to the data and draws one spoke per category.
* A value equal to the number of categories: the chart draws the categories evenly around the circle.
* A value higher than the number of categories: the chart adds empty slots after the last category. For example, with 6 categories and a MaxValue of 7, the radar chart has 7 slots and one is empty.
* A value lower than the number of categories: from OutSystems Charts v3.13.1, the chart ignores the value and draws one spoke per category.

On a Line, Column, Bar, or Area Chart, MaxValue is the last position shown, so the same value leaves one more empty position than on a radar chart. With 6 categories and a MaxValue of 7, a Line Chart shows 8 positions and two are empty, while the radar chart has 7 slots and one is empty. This is expected: the radar chart closes the circle, so the position at MaxValue is the same as the first category.

This behavior applies to text categories. On a numeric or datetime X-axis, **MaxValue** is the maximum value shown, as on the other charts. A maximum set through the Charts API v2, with the **SetHighchartsXAxisConfigs** client action and the Highcharts `xAxis.max` property, is sent to Highcharts as-is. For more information, refer to [Charts API v2](chart-charts-v2.md#apis).
