# my-timetable

Converts RMIT timetable data into a compact JSON output and terminal summary.

Because the read-only timetable sucks and I just want to know when the class times are.

## Usage

1. Clone the repository.
2. Log in to [myTimetable](https://mytimetable.rmit.edu.au/odd-student).
3. Open Developer Tools and navigate to the **Network** tab.
4. Click the **Timetable** tab in the sidebar to trigger the timetable request.
5. Find the `GET` request named `timetable`. Its URL should look something like:

    ```text
    https://mytimetable.rmit.edu.au/odd-student/rest/student/{your-student-id}/scheduler/timetable
    ```

6. Open the request and copy its full **Response** body.
7. Paste the response into a new file named `raw.json` in the project root.
8. Run the parser:

    ```bash
    python3 parse-timetable.py
    ```

## Output

The parsed timetable is saved as a JSON file, with a summary also printed to the terminal.

## Privacy

Your timetable response may contains information, including your student ID and class details. Keep `raw.json` private and avoid committing it to version control.
