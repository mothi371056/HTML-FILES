    <!DOCTYPE html>
    <!--
    Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
    Click nbfs://nbhost/SystemFileSystem/Templates/JSP_Servlet/Html.html to edit this template
    -->
    <html>
        <head>
            <title>title = First Project</title>
            <link rel="stylesheet" href="style.css">
        </head>
        <body>
            <h1>Students Profile Management</h1>
            <fieldset>
                <legend>Students Profile Management</legend>
            <form action="Response.jsp" method = "post">
                <table>
                    <tr>
                        <td>Username</td>
                        <td><input type="text" name="Name"></td>
                    </tr>
                    <tr>
                        <td>Department</td>
                        <td><input type="text" name="Department"></td>
                    </tr>

                    <tr>
                        <td>Year</td>
                        <td><input type="number" name="Year"></td>
                    </tr>
                </table>
                <p>Select your course:</p>
                <input type="radio" id="java" name="Course" value="java">
                <label for="java">Java</label><br>
                <input type="radio" id="javascript" name="Course" value="JavaScript">
                <label for="javascript">JavaScript</label>
                <br>
                <br>
                <input type="submit" class = button-29>

            </form>
        </fieldset>

        </body>
    </html>
