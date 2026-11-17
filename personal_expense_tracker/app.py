import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os


st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Personal Expense Tracker")
st.subheader("Python + Streamlit Data Analytics Dashboard")

FILE_NAME = "expenses.csv"


# Create CSV file if it does not exist
if not os.path.exists(FILE_NAME):

    df = pd.DataFrame(
        columns=[
            "Date",
            "Type",
            "Category",
            "Amount",
            "Description"
        ]
    )

    df.to_csv(FILE_NAME, index=False)


# Load existing data
df = pd.read_csv(FILE_NAME)

# Convert date column
if not df.empty:
    df["Date"] = pd.to_datetime(df["Date"])



st.sidebar.title("📌 Menu")

menu = st.sidebar.radio(
    "Select Option",
    [
        "Dashboard",
        "Add Transaction",
        "View Transactions",
        "Expense Analysis",
        "Reports"
    ]
)



if menu == "Add Transaction":

    st.header("➕ Add Income / Expense")

    date = st.date_input(
        "Date"
    )

    transaction_type = st.selectbox(
        "Transaction Type",
        ["Income", "Expense"]
    )

    if transaction_type == "Income":

        category = st.selectbox(
            "Category",
            [
                "Salary",
                "Business",
                "Freelance",
                "Other Income"
            ]
        )

    else:

        category = st.selectbox(
            "Category",
            [
                "Food",
                "Transport",
                "Education",
                "Shopping",
                "Entertainment",
                "Bills",
                "Medical",
                "Other"
            ]
        )

    amount = st.number_input(
        "Amount (₹)",
        min_value=0.0,
        step=100.0
    )

    description = st.text_input(
        "Description"
    )

    if st.button("💾 Save Transaction"):

        if amount <= 0:

            st.warning("Please enter a valid amount.")

        else:

            new_transaction = pd.DataFrame(
                {
                    "Date": [date],
                    "Type": [transaction_type],
                    "Category": [category],
                    "Amount": [amount],
                    "Description": [description]
                }
            )

            new_transaction.to_csv(
                FILE_NAME,
                mode="a",
                header=False,
                index=False
            )

            st.success("Transaction added successfully!")

            st.rerun()



elif menu == "View Transactions":

    st.header("📋 Transaction History")

    if df.empty:

        st.info("No transactions available.")

    else:

        st.dataframe(
            df,
            use_container_width=True
        )

        st.subheader("🗑️ Delete All Transactions")

        if st.button("Delete All Data"):

            empty_df = pd.DataFrame(
                columns=[
                    "Date",
                    "Type",
                    "Category",
                    "Amount",
                    "Description"
                ]
            )

            empty_df.to_csv(
                FILE_NAME,
                index=False
            )

            st.success("All transactions deleted.")

            st.rerun()



elif menu == "Expense Analysis":

    st.header("📊 Expense Analysis")

    if df.empty:

        st.info("Add transactions to see analysis.")

    else:

        expenses = df[
            df["Type"] == "Expense"
        ]

        if expenses.empty:

            st.info("No expense records available.")

        else:

            # Category-wise expenses
            category_expenses = (
                expenses
                .groupby("Category")["Amount"]
                .sum()
                .sort_values(ascending=False)
            )

            st.subheader("Category-wise Expenses")

            st.dataframe(
                category_expenses
            )

            # Bar Chart
            st.subheader("📊 Expenses by Category")

            fig, ax = plt.subplots()

            category_expenses.plot(
                kind="bar",
                ax=ax
            )

            ax.set_xlabel("Category")
            ax.set_ylabel("Amount (₹)")
            ax.set_title("Category-wise Expense")

            plt.xticks(rotation=45)

            st.pyplot(fig)

            # Pie Chart
            st.subheader("🥧 Expense Distribution")

            fig2, ax2 = plt.subplots()

            category_expenses.plot(
                kind="pie",
                autopct="%1.1f%%",
                ax=ax2
            )

            ax2.set_ylabel("")

            st.pyplot(fig2)



elif menu == "Dashboard":

    st.header("📈 Financial Dashboard")

    if df.empty:

        st.info(
            "No transaction data available. "
            "Please add your first transaction."
        )

    else:

        total_income = df[
            df["Type"] == "Income"
        ]["Amount"].sum()

        total_expense = df[
            df["Type"] == "Expense"
        ]["Amount"].sum()

        balance = total_income - total_expense


        # Dashboard cards
        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "💵 Total Income",
                f"₹{total_income:,.2f}"
            )

        with col2:

            st.metric(
                "💸 Total Expense",
                f"₹{total_expense:,.2f}"
            )

        with col3:

            st.metric(
                "💰 Balance",
                f"₹{balance:,.2f}"
            )


        st.divider()


        # Income vs Expense
        st.subheader("Income vs Expense")

        comparison = pd.DataFrame(
            {
                "Amount": [
                    total_income,
                    total_expense
                ]
            },
            index=[
                "Income",
                "Expense"
            ]
        )

        fig, ax = plt.subplots()

        comparison["Amount"].plot(
            kind="bar",
            ax=ax
        )

        ax.set_ylabel("Amount (₹)")
        ax.set_title("Income vs Expense")

        st.pyplot(fig)



elif menu == "Reports":

    st.header("📑 Financial Reports & Insights")

    if df.empty:

        st.info("No data available for generating reports.")

    else:

        total_income = df[
            df["Type"] == "Income"
        ]["Amount"].sum()

        total_expense = df[
            df["Type"] == "Expense"
        ]["Amount"].sum()

        balance = total_income - total_expense


        st.subheader("Financial Summary")

        st.write(
            f"**Total Income:** ₹{total_income:,.2f}"
        )

        st.write(
            f"**Total Expenses:** ₹{total_expense:,.2f}"
        )

        st.write(
            f"**Remaining Balance:** ₹{balance:,.2f}"
        )


        # Highest spending category
        expenses = df[
            df["Type"] == "Expense"
        ]

        if not expenses.empty:

            category_total = (
                expenses
                .groupby("Category")["Amount"]
                .sum()
            )

            highest_category = (
                category_total.idxmax()
            )

            highest_amount = (
                category_total.max()
            )

            st.subheader("💡 Spending Insight")

            st.info(
                f"Your highest spending category is "
                f"**{highest_category}** "
                f"with ₹{highest_amount:,.2f}."
            )


        # Download report
        st.subheader("⬇️ Download Report")

        csv_data = df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download Transactions CSV",
            data=csv_data,
            file_name="expense_report.csv",
            mime="text/csv"
        )




st.divider()

st.caption(
    "Personal Expense Tracker & Analytics Dashboard | "
    "Developed using Python, Pandas and Streamlit"
)