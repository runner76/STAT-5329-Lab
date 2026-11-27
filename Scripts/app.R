library(shiny)
library(DT)
library(ggplot2)
library(bslib)

setwd("/Users/lcorozco/")
data <- read.csv("diamonds.csv")

head(data)
headers <- colnames(data)

# Define UI for application that draws a histogram
ui <- fluidPage(
  
  # Application title
  titlePanel("Descriptive Statistics for the Diamond Data"),
  tabsetPanel(
    tabPanel("Data", fluid=TRUE,
      sidebarLayout(
        sidebarPanel(
          fileInput("file", "Select a file"),
          
          # you cannot call data() in your ui. 
          # You would have to wrap this in renderUI inside of your server and use
          # uiOutput here in the ui
        ),
        mainPanel(
          DT::dataTableOutput("table")
        )
      )
    ),
    tabPanel("Description", titlePanel("Diamond Prices"), fluid=TRUE,
      mainPanel("Prices of 3,000 round cut diamonds"),
      titlePanel("Description"), 
      mainPanel("A dataset containing the prices and other attributes of a sample of 3000 diamonds. The variables are as follows:"),
      titlePanel("Variables"), 
      mainPanel("price = price in US dollars ($338–$18,791)
          carat = weight of the diamond (0.2–3.00)
          clarity = a measurement of how clear the diamond is (I1 (worst), SI2, SI1, VS2, VS1, VVS2, VVS1, IF (best))
          cut = quality of the cut (Fair, Good, Very Good, Premium, Ideal)
          color = diamond color, from J (worst) to D (best)
          depth = total depth percentage = z / mean(x, y) = 2 * z / (x + y) (54.2–70.80)
          table = width of top of diamond relative to widest point (50–69)
          x = length in mm (3.73–9.42)
          y = width in mm (3.71–9.29)
          z = depth in mm (2.33–5.58)
          date = shipment date")
    ),
    tabPanel("Visualize", fluid=TRUE,
      mainPanel(
        selectInput("var", label = "Select a Column:", choices = headers),
        plotOutput("distPlot")
      )
    )
  )
)

# Define server logic required to draw a histogram
server <- function(input, output) {

  input_file <- reactive({
    if (is.null(input$file)) {
      return("")
    }
    
    # actually read the file
    read.csv(file = input$file$datapath)
  })
    
  output$table <- DT::renderDataTable({
    # render only if there is data available
    req(input_file())
    
    # reactives are only callable inside an reactive context like render
    data <- input_file()
  })
  
  output$distPlot <- renderPlot({
    ggplot(data, aes(x=input$var)) +
      geom_histogram() +
      labs(title = paste("Histogram of", input$var), x = input$var, y = "Count")
  })
}

# Run the application 
shinyApp(ui = ui, server = server)
