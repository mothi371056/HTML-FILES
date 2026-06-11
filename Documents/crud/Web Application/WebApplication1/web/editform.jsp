<%-- 
    Document   : editform.jsp
    Created on : 18-Jan-2023, 9:32:43 am
    Author     : munta
--%>

<%@page contentType="text/html" pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
    <head>
        <meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
        <title>JSP Page</title>
        <link rel="stylesheet" href="style.css">
    </head>
    <body>
        <h1>Students Profile Management</h1>
            <fieldset>
                <legend>Students Profile Management</legend>
            <form action="edit.jsp" method = "post">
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
                        <td><input type="number" name="Year" ></td>
                    </tr>
                </table>
                <p>Select your course:</p>
                <input type="radio" id="java" name="Course" value="java">
                <label for="java">Java</label><br>
                <input type="radio" id="javascript" name="Course" value="JavaScript">
                <label for="javascript">JavaScript</label>
                <br>
                <br>
                <input type="submit" class = button-29 value="Update" name ="Update">
                <input type="hidden" name="id" value ="<%= request.getParameter("id")%>">
            </form>
        </fieldset>
            
    </body>
</html>
