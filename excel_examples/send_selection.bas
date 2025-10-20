' VBA Sample: Send selected cells as JSON to the backend analyze endpoint
Sub SendSelectionToAPI()
    Dim http As Object
    Set http = CreateObject("MSXML2.XMLHTTP")
    Dim url As String
    url = "http://127.0.0.1:8000/ai/analyze"

    Dim sel As Range
    Set sel = Application.Selection

    Dim revenue As Double, expenses As Double
    revenue = Cells(1,1).Value
    expenses = Cells(1,2).Value

    Dim payload As String
    payload = "{""metrics"":{""revenue"":" & revenue & ",""expenses"":" & expenses & "}}"

    http.Open "POST", url, False
    http.setRequestHeader "Content-Type", "application/json"
    http.send payload

    MsgBox "Response: " & http.responseText
End Sub
