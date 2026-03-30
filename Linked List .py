class PrintJob:
   def __init__(self, document_name):
      self.document_name = document_name
      self.next = None

class PrintQueue:
   def __init__(self):
      self.head = None

   def add_job(self, document_name):
        new_job = PrintJob(document_name)
        if not self.head:
           self.head = new_job
           return
        temp = self.head
        while temp.next:
           temp = temp.next
        temp.next = new_job
    
   def process_job(self):
        if not self.head:
            print("No jobs in queue. ")
            return
        print(f"Printing: {self.head.document_name}")
        self.head = self.head.next

   def display_queue(self):
        temp = self.head
        while temp:
            print(temp.document_name,  end=" -> ")
            temp = temp.next
        print("None")

queue = PrintQueue()
queue.add_job("Doc1.pdf")
queue.add_job("Doc2.pdf")
queue.add_job("Doc3.pdf")

queue.display_queue()
queue.process_job()
queue.display_queue()
      